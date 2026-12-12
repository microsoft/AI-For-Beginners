"""A hand-written stand-in for foundry_local_sdk. For tests only; the real SDK is never imported.

It mirrors the few names the Foundry Local preflight uses and records every call in a list.
The calls that would download a model, register one or start a service log themselves and
raise AssertionError. run_probe catches exceptions, so a test checks the call log, not the
exception, to prove the preflight never made them.
"""

import enum
from types import SimpleNamespace

FORBIDDEN_CALLS = ("download", "download_and_register_eps", "start_web_service", "register_model")


class CatalogType(enum.Enum):
    PUBLIC = 0
    LOCAL = 1


class DeviceType(enum.Enum):
    CPU = "CPU"
    GPU = "GPU"
    NPU = "NPU"


class TextItemType(enum.Enum):
    DEFAULT = "default"
    OTHER = "other"


class ToolChoice(enum.Enum):
    AUTO = "auto"
    REQUIRED = "required"
    NONE = "none"


class TextItem:
    def __init__(self, text, type=TextItemType.DEFAULT):
        self.text = text
        self.type = type


class MessageItem:
    def __init__(self, parts):
        self.parts = list(parts)

    @classmethod
    def user(cls, text):
        return cls([TextItem(text)])


class ToolCallItem:
    def __init__(self, call_id, name, arguments):
        self.call_id = call_id
        self.name = name
        self.arguments = arguments


class ToolResultItem:
    def __init__(self, call_id, result):
        self.call_id = call_id
        self.result = result


class SearchOptions:
    def __init__(self, temperature, max_output_tokens):
        self.temperature = temperature
        self.max_output_tokens = max_output_tokens


class RequestOptions:
    def __init__(self, search=None, tool_choice=None):
        self.search = search
        self.tool_choice = tool_choice


class Request:
    def __init__(self):
        self.items = []
        self.options = None

    def add_item(self, item):
        self.items.append(item)
        return self

    def set_options(self, options):
        self.options = options
        return self

    def __enter__(self):
        return self

    def __exit__(self, *exc_info):
        return False


class Response:
    def __init__(self, items):
        self._items = list(items)

    def __iter__(self):
        return iter(self._items)

    def __enter__(self):
        return self

    def __exit__(self, *exc_info):
        return False

    def get_usage(self):
        return SimpleNamespace(prompt_tokens=11, completion_tokens=7)


class ChatSession:
    def __init__(self, model):
        self._model = model
        self.options = None
        self.tool_names = []

    def __enter__(self):
        return self

    def __exit__(self, *exc_info):
        return False

    def set_options(self, options):
        self.options = options

    def add_tool_definition(self, name, description, json_schema):
        self.tool_names.append(name)

    def process_request(self, request):
        self._model.requests.append(request)
        if self._model.process_error is not None:
            raise self._model.process_error
        return Response(self._model.turns.pop(0))


class FakeModel:
    """One alias or one variant. turns holds the items each process_request returns."""

    def __init__(
        self,
        calls,
        model_id,
        alias,
        *,
        device=DeviceType.CPU,
        cached=True,
        size_mb=100,
        license="MIT",
        tool_flag=None,
        turns=None,
        process_error=None,
        unload_error=None,
        variants=(),
    ):
        self._calls = calls
        self.id = model_id
        self.alias = alias
        self.is_cached = cached
        self.is_loaded = False
        self.supports_tool_calling = tool_flag
        self.variants = list(variants)
        self.turns = list(turns or [])
        self.process_error = process_error
        self.unload_error = unload_error
        self.requests = []
        self.info = SimpleNamespace(
            license=license,
            file_size_mb=size_mb,
            runtime=SimpleNamespace(device_type=device, execution_provider="TestProvider"),
        )

    def load(self):
        self._calls.append(("load", self.id))
        self.is_loaded = True

    def unload(self):
        self._calls.append(("unload", self.id))
        if self.unload_error is not None:
            raise self.unload_error
        self.is_loaded = False

    def download(self, *args, **kwargs):
        self._calls.append(("download", self.id))
        raise AssertionError("the preflight must never download a model")


class FakeCatalog:
    def __init__(self, calls, models, catalog_type):
        self._calls = calls
        self._models = list(models)
        self.catalog_type = catalog_type

    def list_models(self):
        return list(self._models)

    def get_model_variant(self, variant_id):
        for model in self._models:
            for variant in model.variants:
                if variant.id == variant_id:
                    return variant
        return None

    def register_model(self, *args, **kwargs):
        self._calls.append(("register_model",))
        raise AssertionError("the preflight must never register a model")


class FakeManager:
    def __init__(self, calls, catalog, close_error=None):
        self._calls = calls
        self._close_error = close_error
        self.catalog = catalog

    def close(self):
        self._calls.append(("close",))
        if self._close_error is not None:
            raise self._close_error

    def download_and_register_eps(self, *args, **kwargs):
        self._calls.append(("download_and_register_eps",))
        raise AssertionError("the preflight must never download execution providers")

    def start_web_service(self, *args, **kwargs):
        self._calls.append(("start_web_service",))
        raise AssertionError("the preflight must never start the service")


class Configuration:
    """Accepts only the two settings the preflight passes; anything else is a test failure."""

    def __init__(self, app_name, model_cache_dir=None):
        self.app_name = app_name
        self.model_cache_dir = model_cache_dir


class ManagerType:
    """Stands for the FoundryLocalManager class: initialize() then instance."""

    def __init__(self, calls, manager, init_error):
        self._calls = calls
        self._manager = manager
        self._init_error = init_error
        self.instance = None

    def initialize(self, config):
        self._calls.append(("initialize", config.app_name, config.model_cache_dir))
        if self._init_error is not None:
            raise self._init_error
        self.instance = self._manager


def say(text):
    """One assistant message holding a text part."""
    return [MessageItem([TextItem(text)])]


def call_tool(name, arguments, call_id="call-1"):
    """One assistant message holding a tool call part."""
    return [MessageItem([ToolCallItem(call_id, name, arguments)])]


def fake_alias(calls, alias, variant_id, *, tool_flag=True, license="MIT", size_mb=500,
               cached=True, gpu_variant_id=None, **behaviour):
    """An alias with one CPU variant (the one probed) and, if asked, one GPU variant."""
    variant = FakeModel(
        calls, variant_id, alias, device=DeviceType.CPU, cached=cached, size_mb=size_mb,
        license=license, **behaviour,
    )
    variants = [variant]
    if gpu_variant_id:
        variants.append(
            FakeModel(
                calls, gpu_variant_id, alias, device=DeviceType.GPU, cached=False,
                size_mb=size_mb // 2, license=license,
            )
        )
    return FakeModel(
        calls, variant_id, alias, device=DeviceType.CPU, cached=cached, size_mb=size_mb,
        license=license, tool_flag=tool_flag, variants=variants,
    )


def build_sdk(calls, models=(), *, catalog_type=CatalogType.PUBLIC, init_error=None,
              close_error=None):
    """The module namespace the preflight is given in place of foundry_local_sdk."""
    catalog = FakeCatalog(calls, models, catalog_type)
    manager = FakeManager(calls, catalog, close_error)
    return SimpleNamespace(
        calls=calls,
        manager=manager,
        Configuration=Configuration,
        FoundryLocalManager=ManagerType(calls, manager, init_error),
        CatalogType=CatalogType,
        ChatSession=ChatSession,
        MessageItem=MessageItem,
        Request=Request,
        RequestOptions=RequestOptions,
        SearchOptions=SearchOptions,
        TextItem=TextItem,
        TextItemType=TextItemType,
        ToolCallItem=ToolCallItem,
        ToolChoice=ToolChoice,
        ToolResultItem=ToolResultItem,
    )


def forbidden_calls(calls):
    """The calls in the log that the preflight must never make."""
    return [call for call in calls if call[0] in FORBIDDEN_CALLS]
