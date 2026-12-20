# ਮਾਡਲ ਪ੍ਰੀਫਲਾਈਟ

ਦੋ ਛੋਟੀਆਂ ਜਾਂਚਾਂ, ਜੋ ਯੋਗਦਾਨਕਰਤਾ ਨੂੰ ਮਿਤੀ ਵਾਲੇ ਸਬੂਤ ਨਾਲ ਇਹ ਦਿਖਾਉਣ ਵਿੱਚ ਮਦਦ ਕਰਦੀਆਂ ਹਨ ਕਿ
ਕਿਸੇ ਮਾਡਲ ਨੂੰ ਪਾਠ ਵਿੱਚ ਵਰਤਿਆ ਜਾ ਸਕਦਾ ਹੈ। ਜਿਸ ਨਮੂਨੇ ਦੀ ਨਿਰਭਰਤਾ ਮਾਡਲ ਉੱਤੇ ਹੋਵੇ, ਉਸ ਨੂੰ ਮਰਜ ਜਾਂ ਪ੍ਰਕਾਸ਼ਿਤ ਕਰਨ ਤੋਂ ਪਹਿਲਾਂ ਇੱਕ ਜਾਂਚ ਚਲਾਓ
ਅਤੇ ਇਸ ਦਾ ਨਤੀਜਾ ਪੁੱਲ ਰਿਕਵੈਸਟ ਨਾਲ ਰੱਖੋ।

| ਟੂਲ | ਇਹ ਕਿਸ ਸਵਾਲ ਦਾ ਜਵਾਬ ਦਿੰਦਾ ਹੈ | ਫ਼ਾਈਲ |
|---|---|---|
| ਲਾਈਫ਼ਸਾਈਕਲ ਪ੍ਰੀਫਲਾਈਟ | ਕੀ ਇਸ ਕਲਾਊਡ ਮਾਡਲ ਨੂੰ, ਬਿਲਕੁਲ ਇਸੇ ਵਰਜਨ, ਖੇਤਰ ਅਤੇ ਡਿਪਲੌਇਮੈਂਟ ਕਿਸਮ ਵਿੱਚ, ਸਮੀਖਿਆ ਦੀ ਮਿਤੀ ਤੋਂ ਛੇ ਕੈਲੰਡਰ ਮਹੀਨੇ ਬਾਅਦ ਵੀ ਸੇਵਾ ਦਿੱਤੀ ਜਾ ਰਹੀ ਹੈ? | `lifecycle_preflight.py` |
| Foundry Local ਪ੍ਰੀਫਲਾਈਟ | ਕੀ ਪਿੰਨ ਕੀਤੇ SDK ਵਾਲੀ ਮਸ਼ੀਨ ਉੱਤੇ Foundry Local ਅਲਿਆਸ ਨੂੰ ਪਾਠ ਵਿੱਚ ਵਰਤਿਆ ਜਾ ਸਕਦਾ ਹੈ? | `foundry_local_preflight.py` |

ਦੋਵੇਂ ਟੂਲ ਸਿਰਫ਼ Python ਦੀ ਮਿਆਰੀ ਲਾਇਬ੍ਰੇਰੀ ਵਰਤਦੇ ਹਨ। ਹਰੇਕ ਸਧਾਰਨ
ਫੰਕਸ਼ਨਾਂ ਦਾ ਸਮੂਹ ਹੈ, ਜੋ ਹਵਾਲਾ ਮਿਤੀ ਅਤੇ ਡਾਟਾ ਲੈਂਦੇ ਹਨ ਅਤੇ ਕਾਰਨਾਂ ਸਮੇਤ ਫ਼ੈਸਲਾ ਦਿੰਦੇ ਹਨ,
ਨਾਲ ਹੀ ਇੱਕ ਹਲਕੀ ਕਮਾਂਡ ਲਾਈਨ ਵੀ ਹੈ। ਲਾਈਫ਼ਸਾਈਕਲ ਪ੍ਰੀਫਲਾਈਟ ਤੁਹਾਡੇ ਵੱਲੋਂ ਦਿੱਤੀਆਂ ਦੋ JSON ਫ਼ਾਈਲਾਂ ਪੜ੍ਹਦਾ ਹੈ
ਅਤੇ ਕੋਈ ਨੈੱਟਵਰਕ ਕਾਲ ਨਹੀਂ ਕਰਦਾ। Foundry Local ਪ੍ਰੀਫਲਾਈਟ
ਸੰਭਾਲੀਆਂ ਹੋਈਆਂ ਕੈਟਾਲਾਗ ਫ਼ਾਈਲਾਂ ਪੜ੍ਹਦਾ ਹੈ; ਸਿਰਫ਼ ਵਿਕਲਪੀ `--live` ਜਾਂਚ ਇੰਸਟਾਲ ਕੀਤੇ SDK ਦੀ ਵਰਤੋਂ ਕਰਦੀ ਹੈ।
ਕੋਈ ਵੀ ਟੂਲ ਮਾਡਲ ਡਾਊਨਲੋਡ ਨਹੀਂ ਕਰਦਾ ਜਾਂ Foundry Local ਸੇਵਾ ਸ਼ੁਰੂ ਨਹੀਂ ਕਰਦਾ।

| ਐਗਜ਼ਿਟ ਕੋਡ | ਫ਼ੈਸਲਾ | ਅਰਥ |
|---|---|---|
| 0 | ਮਨਜ਼ੂਰ | ਹਰੇਕ ਆਈਟਮ ਨੇ ਹਰ ਨਿਯਮ ਪਾਸ ਕੀਤਾ। |
| 1 | ਰੱਦ | ਘੱਟੋ-ਘੱਟ ਇੱਕ ਨਿਯਮ ਨੇ ਆਈਟਮ ਰੱਦ ਕੀਤੀ। |
| 2 | ਚਲਾਇਆ ਨਹੀਂ ਗਿਆ | ਕੁਝ ਵੀ ਸਾਬਤ ਨਹੀਂ ਹੋਇਆ: ਡਾਟਾ, ਟੂਲਿੰਗ ਜਾਂ ਸਾਈਨ-ਇਨ ਮੌਜੂਦ ਨਹੀਂ ਸੀ। ਇਹ ਨਾ ਅਸਫਲਤਾ ਹੈ ਅਤੇ ਨਾ ਹੀ ਮਨਜ਼ੂਰੀ। ਜੇ ਕਮਾਂਡ ਲਾਈਨ ਨੂੰ ਪਾਰਸ ਨਹੀਂ ਕੀਤਾ ਜਾ ਸਕਦਾ, ਤਾਂ ਇਹ ਵੀ 2 ਨਾਲ ਬੰਦ ਹੁੰਦੀ ਹੈ। |

ਹਰੇਕ ਟੂਲ ਆਪਣਾ JSON ਨਤੀਜਾ stdout ਉੱਤੇ ਅਤੇ ਛੋਟਾ ਸਾਰ stderr ਉੱਤੇ ਛਾਪਦਾ ਹੈ।
PowerShell ਵਿੱਚ ਐਗਜ਼ਿਟ ਕੋਡ ਪੜ੍ਹਨ ਲਈ `$LASTEXITCODE`. `--output PATH` ਇਹ ਵੀ ਲਿਖਦਾ ਹੈ
JSON ਨੂੰ UTF-8 ਫ਼ਾਈਲ ਵਿੱਚ।

ਮਨਜ਼ੂਰ ਨਤੀਜਾ ਮਿਤੀ ਵਾਲਾ ਰਿਕਾਰਡ ਹੈ, ਗਾਰੰਟੀ ਨਹੀਂ। ਪ੍ਰਦਾਤਾ ਆਪਣਾ
ਕਾਰਜਕ੍ਰਮ ਬਦਲ ਸਕਦੇ ਹਨ, ਐਮਰਜੈਂਸੀ ਰਿਟਾਇਰਮੈਂਟ ਸਮੇਤ। ਪ੍ਰੀਫਲਾਈਟ ਮੁੜ ਚਲਾਓ
ਮਰਜ ਤੋਂ ਪਹਿਲਾਂ ਅਤੇ ਪ੍ਰਕਾਸ਼ਨ ਤੋਂ ਪਹਿਲਾਂ, ਇਸ ਤੋਂ ਬਾਅਦ ਹਰ ਮਹੀਨੇ, ਅਤੇ ਲਾਈਫ਼ਸਾਈਕਲ ਨੋਟਿਸ ਮਿਲਦਿਆਂ ਹੀ।
ਜਾਣ-ਬੁੱਝ ਕੇ "ਸੁਰੱਖਿਅਤ" ਮਾਡਲਾਂ ਦੀ ਕੋਈ ਸੂਚੀ ਨਹੀਂ ਹੈ:
ਸਬੂਤ ਹੀ ਫ਼ੈਸਲਾ ਹੈ। ਪ੍ਰੀਫਲਾਈਟ ਕਲਾਊਡ ਡਿਪਲੌਇਮੈਂਟ ਦੀਆਂ ਇਜਾਜ਼ਤਾਂ, ਕੋਟਾ,
ਕਨੈਕਸ਼ਨਾਂ ਜਾਂ ਟੂਲ ਸਹਾਇਤਾ ਦੀ ਜਾਂਚ ਨਹੀਂ ਕਰਦੇ।

## ਟੈਸਟ ਚਲਾਓ

ਰਿਪੋਜ਼ਟਰੀ ਦੇ ਰੂਟ ਤੋਂ:

```powershell
python -m unittest discover -s etc/model-preflight/tests -v
```

ਟੈਸਟਾਂ ਲਈ ਨੈੱਟਵਰਕ, Azure ਸਬਸਕ੍ਰਿਪਸ਼ਨ ਜਾਂ Foundry Local ਦੀ ਲੋੜ ਨਹੀਂ। ਇਹ
ਵਿੱਚਲੀਆਂ ਫ਼ਾਈਲਾਂ `fixtures/` ਅਤੇ ਟੈਸਟ ਡਬਲ ਵਰਤਦੇ ਹਨ, ਅਤੇ ਜੇ ਪ੍ਰੀਫਲਾਈਟ ਕੋਈ
ਨੈੱਟਵਰਕ ਕਨੈਕਸ਼ਨ ਖੋਲ੍ਹਦਾ ਹੈ ਤਾਂ ਅਸਫਲ ਹੋ ਜਾਂਦੇ ਹਨ। ਇਹ Python 3.10, 3.11, 3.12, 3.13, 3.14 ਅਤੇ 3.15.2 ਉੱਤੇ ਪਾਸ ਹੁੰਦੇ ਹਨ
(ਸਿਰਫ਼ Windows ਉੱਤੇ, 2026-12-12 ਨੂੰ ਚਲਾਏ ਗਏ). ਕੁਝ ਟੈਸਟ ਥੋੜ੍ਹੇ ਸਮੇਂ ਲਈ `scratch-*`
ਟੈਸਟ ਫ਼ਾਈਲਾਂ ਦੇ ਨਾਲ ਫੋਲਡਰ ਬਣਾਉਂਦੇ ਅਤੇ ਉਹਨਾਂ ਨੂੰ ਹਟਾਉਂਦੇ ਹਨ; ਰੁਕਾਵਟ ਆਏ ਚਲਾਏ ਜਾਣ ਤੋਂ ਬਾਅਦ ਜੇ ਕੋਈ ਬਾਕੀ ਰਹਿ ਜਾਣ ਤਾਂ ਉਹਨਾਂ ਨੂੰ ਮਿਟਾ ਦਿਓ।
।

## ਲਾਈਫ਼ਸਾਈਕਲ ਪ੍ਰੀਫਲਾਈਟ

### ਇਹ ਕੀ ਫ਼ੈਸਲਾ ਕਰਦਾ ਹੈ

ਭੇਜੇ ਜਾਣ ਵਾਲੇ ਹਰੇਕ ਨਮੂਨੇ ਲਈ ਪ੍ਰੀਫਲਾਈਟ ਮਾਡਲ, ਸਟੀਕ ਵਰਜਨ,
ਟਿਕਾਣੇ, ਡਿਪਲੌਇਮੈਂਟ ਕਿਸਮ ਅਤੇ ਅੱਪਗ੍ਰੇਡ ਨੀਤੀ ਦਾ ਸਮੂਹ ਲੈਂਦਾ ਹੈ, ਅਤੇ ਇਸ ਨੂੰ ਲਾਈਫ਼ਸਾਈਕਲ
ਰਿਕਾਰਡ ਨਾਲ ਜਾਂਚਦਾ ਹੈ। ਲੁਕੀਆਂ ਨਿਰਭਰਤਾਵਾਂ (ਜਿਵੇਂ ਗ੍ਰੇਡਰ, ਟੂਲ ਮਾਡਲ, ਏਜੰਟ ਪਰਿਭਾਸ਼ਾ ਜਾਂ
ਰਾਊਟਰ) ਉੱਤੇ ਵੀ ਇਹੋ ਨਿਯਮ ਲਾਗੂ ਹੁੰਦੇ ਹਨ, ਅਤੇ ਅਸਫਲ ਨਿਰਭਰਤਾ ਨਮੂਨੇ ਨੂੰ ਰੱਦ ਕਰਦੀ ਹੈ। ਇੱਕ
ਡਿਪਲੌਇਮੈਂਟ ਨਾਮ ਜਾਂ ਵਾਤਾਵਰਣ ਵੇਰੀਏਬਲ ਮਾਡਲ ਦੀ ਪਛਾਣ ਨਹੀਂ ਹੁੰਦਾ: ਲਿਖੋ ਕਿ
ਇਹ ਕਿਸ ਚੀਜ਼ ਵਿੱਚ ਬਦਲਦਾ ਹੈ।

ਕੱਟਆਫ਼ ਹਵਾਲਾ ਮਿਤੀ ਤੋਂ ਛੇ ਕੈਲੰਡਰ ਮਹੀਨੇ ਅੱਗੇ ਦੀ ਮਿਤੀ ਹੈ, ਜਿਸ ਨੂੰ ਮਹੀਨੇ ਦੇ ਅੰਤ ਤੱਕ ਸੀਮਿਤ ਕੀਤਾ ਜਾਂਦਾ ਹੈ:
2026-12-11 ਤੋਂ 2027-06-11 ਬਣਦਾ ਹੈ ਅਤੇ 2026-08-31 ਤੋਂ 2027-02-28। ਨਮੂਨਾ
ਸਿਰਫ਼ ਤਾਂ ਹੀ ਮਨਜ਼ੂਰ ਹੁੰਦਾ ਹੈ ਜਦੋਂ ਬਰਤਰਫ਼ੀ ਅਤੇ ਰਿਟਾਇਰਮੈਂਟ ਦੋਵੇਂ
ਕੱਟਆਫ਼ ਤੋਂ ਸਖ਼ਤੀ ਨਾਲ ਬਾਅਦ ਹੋਣ। ਕੱਟਆਫ਼ ਵਾਲਾ ਮੀਲਪੱਥਰ ਰੱਦ ਹੁੰਦਾ ਹੈ। ਰਿਟਾਇਰਮੈਂਟ ਤੋਂ ਬਾਅਦ,
ਮਾਡਲ ਲਈ ਬੇਨਤੀਆਂ `410 Gone`.

ਟੂਲ ਫੇਲ-ਕਲੋਜ਼ ਢੰਗ ਨਾਲ ਕੰਮ ਕਰਦਾ ਹੈ। ਰੱਦ ਕਰਨ ਦੀਆਂ ਦੋ ਕਿਸਮਾਂ ਹਨ:

| ਕਿਸਮ | ਕਦੋਂ | ਯੋਗਦਾਨਕਰਤਾ ਕੀ ਕਰ ਸਕਦਾ ਹੈ |
|---|---|---|
| ਬਾਹਰ ਰੱਖਿਆ ਗਿਆ | ਸਬੂਤ ਦੱਸਦਾ ਹੈ ਕਿ ਮਾਡਲ ਢੁੱਕਵਾਂ ਨਹੀਂ: ਪ੍ਰੀਵਿਊ, ਪੁਰਾਣਾ, ਬਰਤਰਫ਼ ਕੀਤਾ ਜਾ ਰਿਹਾ, ਬਰਤਰਫ਼ ਜਾਂ ਰਿਟਾਇਰਡ ਪੜਾਅ; ਮਿਆਦ ਦੇ ਅੰਦਰ ਆਉਂਦਾ ਮੀਲਪੱਥਰ; ਜਾਂ ਅੱਪਗ੍ਰੇਡ ਨੀਤੀ ਜਾਂ ਡਿਪਲੌਇਮੈਂਟ ਜੋ ਕਿਸੇ ਹੋਰ ਵਰਜਨ ਉੱਤੇ ਜਾ ਸਕਦਾ ਹੈ। | ਕੋਈ ਹੋਰ ਮਾਡਲ ਚੁਣੋ। |
| ਪੁਸ਼ਟੀ ਨਹੀਂ ਹੋਈ | ਸਬੂਤ ਗੁੰਮ, ਪੁਰਾਣਾ, ਆਪਸ ਵਿੱਚ ਵਿਰੋਧੀ ਜਾਂ ਕਿਸੇ ਹੋਰ ਖੇਤਰ, ਡਿਪਲੌਇਮੈਂਟ ਕਿਸਮ ਜਾਂ ਵਰਜਨ ਬਾਰੇ ਹੈ; ਜਾਂ ਮਿਤੀ ਸਿਰਫ਼ ਹੇਠਲੀ ਸੀਮਾ ਹੈ ਜੋ ਕੱਟਆਫ਼ ਤੋਂ ਬਾਅਦ ਨਹੀਂ ਹੈ। | ਸਬੂਤ ਠੀਕ ਕਰੋ, ਜਾਂ ਸਿਰਫ਼ ਸਥਾਨਕ ਅਭਿਆਸ ਦੀ ਪੇਸ਼ਕਸ਼ ਕਰੋ। |

### ਹੇਠਲੀਆਂ ਸੀਮਾਵਾਂ ਅਤੇ ਪੜਾਅ

ਕਿਸੇ ਰਿਕਾਰਡ ਵਿੱਚ ਮਿਤੀ ਨੂੰ ਹੇਠਲੀ ਸੀਮਾ ਵਜੋਂ ਦਰਸਾਇਆ ਜਾ ਸਕਦਾ ਹੈ, ਜਿਸ ਦਾ ਅਰਥ ਹੈ "ਇਸ ਤੋਂ ਪਹਿਲਾਂ ਨਹੀਂ"। ਕੱਟਆਫ਼ ਤੋਂ ਬਾਅਦ ਦੀ ਹੇਠਲੀ
ਸੀਮਾ ਪਾਸ ਹੁੰਦੀ ਹੈ; ਇਸ ਦੇ ਬਰਾਬਰ ਜਾਂ ਇਸ ਤੋਂ ਪਹਿਲਾਂ ਵਾਲੀ ਸੀਮਾ ਦੀ ਪੁਸ਼ਟੀ ਨਹੀਂ ਹੁੰਦੀ, ਕਿਉਂਕਿ
ਅਸਲ ਮਿਤੀ ਦੇ ਕੱਟਆਫ਼ ਤੋਂ ਬਾਅਦ ਹੋਣ ਦਾ ਪਤਾ ਨਹੀਂ। ਹੇਠਲੀਆਂ ਸੀਮਾਵਾਂ ਦੀ ਇਜਾਜ਼ਤ ਸਿਰਫ਼ ਉਦੋਂ ਹੈ ਜਦੋਂ
ਰਿਕਾਰਡ ਇਹ ਦੱਸੇ ਕਿ `cloud` ਇਹ `public` ਹੈ `fine_tuned` ਹੈ `false`। ਕੀ
ਪ੍ਰਕਾਸ਼ਕ ਅਸਾਧਾਰਣ ਲਾਈਫ਼ਸਾਈਕਲ ਦੀ ਪਾਲਣਾ ਕਰਦਾ ਹੈ, ਇਹ ਸਮੀਖਿਅਕ ਦਾ ਫ਼ੈਸਲਾ ਹੈ,
ਟੂਲ ਦਾ ਨਹੀਂ।

ਸਿਰਫ਼ ਨੀਤੀ ਦੀ ਗਣਨਾ ਤੋਂ ਹੇਠਲੀ ਸੀਮਾ ਨਾ ਕੱਢੋ। ਪ੍ਰਕਾਸ਼ਿਤ
ਰਿਟਾਇਰਮੈਂਟ ਮਿਤੀ `gpt-5.2` ਵਰਜਨ ਦੀ `2025-12-11` 2027-06-08 ਹੈ, ਜੋ
ਵਰਜਨ ਦੀ ਮਿਤੀ ਤੋਂ 18 ਮਹੀਨੇ ਬਾਅਦ ਦੀ ਮਿਤੀ (2027-06-11)ਤੋਂ ਤਿੰਨ ਦਿਨ ਪਹਿਲਾਂ ਹੈ, ਇਸ ਲਈ
ਨੀਤੀ ਦੇ ਆਧਾਰ 'ਤੇ ਕੱਢੀ ਮਿਤੀ ਅਸਲ ਮਿਤੀ ਤੋਂ ਬਾਅਦ ਦੀ ਹੋ ਸਕਦੀ ਹੈ। ਹੇਠਲੀ ਸੀਮਾ ਸਿਰਫ਼ ਉਦੋਂ ਦਰਜ ਕਰੋ ਜਦੋਂ ਕੋਈ
ਦਸਤਾਵੇਜ਼ ਇਸ ਦੀ ਗਾਰੰਟੀ ਦਿੰਦਾ ਹੋਵੇ, ਅਤੇ ਸਬੂਤ ਵਿੱਚ ਉਸ ਦਸਤਾਵੇਜ਼ ਦਾ ਨਾਮ ਦਿਓ।

ਸਿਰਫ਼ `GenerallyAvailable` (ਜਾਂ `GA`) ਪਾਸ ਹੁੰਦਾ ਹੈ। Models API ਇਹ ਵੀ ਰਿਪੋਰਟ ਕਰ ਸਕਦਾ ਹੈ
`Stable`ਜਿਸ ਨੂੰ ਪ੍ਰੀਫਲਾਈਟ ਦੀ ਪੁਸ਼ਟੀ ਨਾ ਹੋਈ ਵਜੋਂ ਲੈਂਦਾ ਹੈ:
ਰਿਟਾਇਰਮੈਂਟ ਕਾਰਜਕ੍ਰਮ ਵਿੱਚ ਪੜਾਅ ਦੀ ਪੁਸ਼ਟੀ ਕਰੋ ਅਤੇ `GenerallyAvailable` ਇਸ ਨੂੰ ਸਬੂਤ ਨਾਲ ਦਰਜ ਕਰੋ।

### ਇਨਪੁੱਟ

ਦੋ JSON ਫ਼ਾਈਲਾਂ। `fixtures/lifecycle/` ਵਿੱਚਲੇ ਨਮੂਨੇ ਹਰ ਖੇਤਰ ਦਿਖਾਉਂਦੇ ਹਨ।

ਇਨਵੈਂਟਰੀ ਇੱਕ ਆਬਜੈਕਟ ਹੈ ਜਿਸ ਵਿੱਚ `samples` ਸੂਚੀ ਹੁੰਦੀ ਹੈ (ਸਧਾਰਨ ਸੂਚੀ ਵੀ ਕੰਮ ਕਰਦੀ ਹੈ)ਹਰ ਭੇਜੇ ਜਾਣ ਵਾਲੇ ਨਮੂਨੇ ਲਈ ਇੱਕ
ਐਂਟਰੀ:

| ਖੇਤਰ | ਅਰਥ |
|---|---|
| `sample_path` | ਨੋਟਬੁੱਕ, ਸਕ੍ਰਿਪਟ ਜਾਂ ਪਾਠ ਫ਼ਾਈਲ ਜੋ ਮਾਡਲ ਵਰਤਦੀ ਹੈ। |
| `publisher` | ਵਿਕਲਪੀ। ਮਾਡਲ ਦਾ ਪ੍ਰਕਾਸ਼ਕ। |
| `model` | ਪ੍ਰਦਾਤਾ ਵੱਲੋਂ ਪ੍ਰਕਾਸ਼ਿਤ ਮਾਡਲ ਦਾ ਨਾਮ। |
| `version` | ਸਮੀਖਿਆ ਕੀਤਾ ਗਿਆ ਸਟੀਕ ਵਰਜਨ। `latest`, `default`, `auto` ਅਤੇ ਖਾਲੀ ਮੁੱਲ ਰੱਦ ਕੀਤੇ ਜਾਂਦੇ ਹਨ। |
| `location` | ਡਿਪਲੌਇਮੈਂਟ ਦਾ Azure ਖੇਤਰ। |
| `deployment_type` | ਡਿਪਲੌਇਮੈਂਟ SKU, ਉਦਾਹਰਨ ਲਈ `GlobalStandard`. |
| `upgrade_policy` | `NoAutoUpgrade` (`None` ਨੂੰ ਵੀ ਸਵੀਕਾਰ ਕੀਤਾ ਜਾਂਦਾ ਹੈ). ਉਹ ਨੀਤੀ ਜੋ ਡਿਪਲੌਇਮੈਂਟ ਨੂੰ ਕਿਸੇ ਹੋਰ ਵਰਜਨ ਉੱਤੇ ਲਿਜਾ ਸਕਦੀ ਹੈ, ਰੱਦ ਕੀਤੀ ਜਾਂਦੀ ਹੈ। |
| `resolved_version` | ਵਿਕਲਪੀ। ਡਿਪਲੌਇਮੈਂਟ ਇਸ ਵੇਲੇ ਜੋ ਵਰਜਨ ਸੇਵਾ ਦਿੰਦੀ ਹੈ। ਇਸ ਤੋਂ ਵੱਖਰਾ ਮੁੱਲ `version` ਬਦਲੇ ਹੋਏ ਅਲਿਆਸ ਵਜੋਂ ਰੱਦ ਕੀਤਾ ਜਾਂਦਾ ਹੈ। |
| `dependencies` | ਵਿਕਲਪੀ। ਲੁਕੀਆਂ ਨਿਰਭਰਤਾਵਾਂ, ਹਰੇਕ ਵਿੱਚ ਇੱਕ `role` ਅਤੇ ਉਹੀ ਸਮੂਹ ਖੇਤਰ, ਉਦਾਹਰਨ ਲਈ ਗ੍ਰੇਡਰ ਮਾਡਲ। |

ਲਾਈਫ਼ਸਾਈਕਲ ਡਾਟਾ ਇੱਕ ਆਬਜੈਕਟ ਹੈ ਜਿਸ ਵਿੱਚ `records` ਸੂਚੀ ਹੁੰਦੀ ਹੈ (ਸਧਾਰਨ ਸੂਚੀ ਵੀ ਕੰਮ ਕਰਦੀ ਹੈ)
ਅਤੇ `authenticated`:

| ਖੇਤਰ | ਅਰਥ |
|---|---|
| `model`, `version`, `location`, `deployment_type` | ਉਹ ਸਮੂਹ ਜਿਸ ਦਾ ਰਿਕਾਰਡ ਵਰਣਨ ਕਰਦਾ ਹੈ। ਕਿਸੇ ਹੋਰ ਖੇਤਰ ਜਾਂ ਡਿਪਲੌਇਮੈਂਟ ਕਿਸਮ ਦਾ ਰਿਕਾਰਡ ਇਸ ਲਈ ਸਬੂਤ ਨਹੀਂ ਹੈ। |
| `cloud`, `fine_tuned` | ਹੇਠਲੀ ਸੀਮਾ ਦੀ ਇਜਾਜ਼ਤ ਦੇਣ ਲਈ ਦੋਵੇਂ ਲਾਜ਼ਮੀ ਹਨ: `public` ਅਤੇ `false`. |
| `stage` | `GenerallyAvailable` ਜਾਂ `GA` ਪਾਸ ਹੁੰਦਾ ਹੈ। `Preview` ਅਤੇ `Legacy` ਨੂੰ ਬਾਹਰ ਰੱਖਿਆ ਜਾਂਦਾ ਹੈ, ਜਿਵੇਂ `Deprecating`, `Deprecated` ਅਤੇ `Retired`. |
| `deprecation_date`, `retirement_date` | ਇੱਕ ਮਿਤੀ, ਜਿਵੇਂ `2027-06-08` ਜਾਂ ਮਿਤੀ ਅਤੇ ਸਮਾਂ। ਗੁੰਮ ਜਾਂ ਅਵੈਧ ਮੁੱਲ ਦੀ ਪੁਸ਼ਟੀ ਨਹੀਂ ਹੁੰਦੀ। |
| `deprecation_lower_bound`, `retirement_lower_bound` | `true` ਜਦੋਂ ਮਿਤੀ ਸਿਰਫ਼ ਹੇਠਲੀ ਸੀਮਾ ਹੋਵੇ। |
| `deprecation_evidence`, `retirement_evidence` | ਉਹ ਲਿਖਤ ਜੋ ਦੱਸਦੀ ਹੈ ਕਿ ਹਰੇਕ ਮਿਤੀ ਕਿੱਥੋਂ ਲਈ ਗਈ। ਲਾਜ਼ਮੀ। |
| `sources` | ਘੱਟੋ-ਘੱਟ ਇੱਕ ਸਰੋਤ: ਦਸਤਾਵੇਜ਼ੀ ਲਿੰਕ ਜਾਂ ਚਲਾਈ ਗਈ ਕਮਾਂਡ। |
| `checked_utc` | ਡਾਟਾ ਪੜ੍ਹੇ ਜਾਣ ਦੀ UTC ਮਿਤੀ। ਹਵਾਲਾ ਮਿਤੀ ਤੋਂ ਇੱਕ ਕੈਲੰਡਰ ਮਹੀਨੇ ਤੋਂ ਵੱਧ ਪੁਰਾਣੀ ਜਾਂਚ ਪੁਰਾਣੀ ਮੰਨੀ ਜਾਂਦੀ ਹੈ। |
| `authenticated` | ਸਵੈ-ਘੋਸ਼ਿਤ: ਪ੍ਰੀਫਲਾਈਟ ਇਸ ਦੀ ਜਾਂਚ ਨਹੀਂ ਕਰ ਸਕਦਾ। `false` ਦਾ ਮਤਲਬ ਹੈ ਕਿ ਡਾਟਾ ਸਾਈਨ ਇਨ ਕੀਤੇ ਬਿਨਾਂ ਨਿਰਯਾਤ ਕੀਤਾ ਗਿਆ ਸੀ; ਇਹ ਸਬੂਤ ਨਹੀਂ ਹੈ ਅਤੇ ਰਨ ਨਹੀਂ ਚਲਾਇਆ ਜਾਂਦਾ। |

### ਇਸ ਨੂੰ ਚਲਾਓ

ਨਤੀਜਾ `--reference-date` ਹਰ ਦਿਨ ਇੱਕੋ ਜਿਹਾ ਰੱਖਣ ਲਈ
ਅੱਜ ਦੀ UTC ਮਿਤੀ ਵਰਤਣ ਲਈ।

```powershell
python etc/model-preflight/lifecycle_preflight.py --inventory etc/model-preflight/fixtures/lifecycle/inventory_eligible.json --lifecycle etc/model-preflight/fixtures/lifecycle/records.json --reviewer "Your Name" --reference-date 2026-12-11
```

```text
Lifecycle preflight: reference date 2026-12-11, cutoff 2027-06-11
  ACCEPTED  example-samples/eligible/chat-basic.ipynb  example-chat-model 2026-09-01
      next review on or before 2027-01-11
  ACCEPTED  example-samples/eligible/chat-with-grader.ipynb  example-chat-model 2026-09-01
      next review on or before 2027-01-11
Decision: ACCEPTED (2 accepted, 0 rejected)
```

ਰਿਗ੍ਰੈਸ਼ਨ ਇਨਵੈਂਟਰੀ ਵਿੱਚ `gpt-5.2` ਵਰਜਨ `2025-12-11`, `gpt-4o-mini`
ਵਰਜਨ `2024-07-18` ਅਤੇ ਇੱਕ Mistral ਮਾਡਲ ਹੈ, ਜਿਸ ਦੀ ਬਰਤਰਫ਼ੀ ਸਿਰਫ਼ ਕਾਰਜਕ੍ਰਮ ਦੇ ਫੁੱਟਨੋਟ ਵਿੱਚ ਹੈ। ਤਿੰਨੇ ਉਸ ਮਿਤੀ ਨੂੰ ਰੱਦ ਹੁੰਦੇ ਹਨ:
।

```powershell
python etc/model-preflight/lifecycle_preflight.py --inventory etc/model-preflight/fixtures/lifecycle/inventory_regression.json --lifecycle etc/model-preflight/fixtures/lifecycle/records.json --reviewer "Your Name" --reference-date 2026-12-11
```

```text
Lifecycle preflight: reference date 2026-12-11, cutoff 2027-06-11
  REJECTED  example-samples/regression/gpt-5.2-retires-inside-window.ipynb  gpt-5.2 2025-12-11
      - deprecation_not_after_cutoff (unverified): the deprecation lower bound 2026-12-11 is on or before the cutoff 2027-06-11, so the real date is not shown to be later
      - retirement_not_after_cutoff (excluded): the retirement on 2027-06-08 is on or before the cutoff 2027-06-11
  REJECTED  example-samples/regression/gpt-4o-mini-already-deprecated.ipynb  gpt-4o-mini 2024-07-18
      - stage_not_ga (excluded): stage 'Deprecating' is no longer generally available
      - unknown_deprecation_date (unverified): the deprecation date is missing or is not a valid date
      - retirement_not_after_cutoff (excluded): the retirement on 2027-04-14 is on or before the cutoff 2027-06-11
  REJECTED  example-samples/regression/mistral-document-ai-2512-footnote.ipynb  mistral-document-ai-2512 1
      - deprecation_not_after_cutoff (excluded): the deprecation on 2026-12-15 is on or before the cutoff 2027-06-11
      - retirement_not_after_cutoff (excluded): the retirement on 2027-02-15 is on or before the cutoff 2027-06-11
Decision: REJECTED (0 accepted, 3 rejected)
```

ਸਾਈਨ ਇਨ ਕੀਤੇ ਬਿਨਾਂ ਨਿਰਯਾਤ ਕੀਤਾ ਡਾਟਾ ਸਬੂਤ ਨਹੀਂ ਹੈ। ਰਨ ਨਹੀਂ
ਚਲਾਇਆ ਜਾਂਦਾ ਅਤੇ ਕੋਈ ਨੈੱਟਵਰਕ ਕਾਲ ਨਹੀਂ ਕਰਦਾ:

```powershell
python etc/model-preflight/lifecycle_preflight.py --inventory etc/model-preflight/fixtures/lifecycle/inventory_eligible.json --lifecycle etc/model-preflight/fixtures/lifecycle/records_unauthenticated.json --reviewer "Your Name" --reference-date 2026-12-11
```

```text
Lifecycle preflight: reference date 2026-12-11, cutoff 2027-06-11
Decision: NOT EXECUTED. Nothing was checked and no network call was made.
  - no_lifecycle_data: There are no lifecycle records, so nothing can be evidenced.
  - not_authenticated: The lifecycle data was exported without signing in; it is not evidence.
```

ਆਪਣੇ ਨਮੂਨਿਆਂ ਦੀ ਸਮੀਖਿਆ ਲਈ, ਇਹੀ ਕਮਾਂਡ ਆਪਣੀਆਂ ਫ਼ਾਈਲਾਂ ਵੱਲ ਦਿਓ:

```powershell
python etc/model-preflight/lifecycle_preflight.py --inventory my-inventory.json --lifecycle my-lifecycle.json --reviewer "Your Name"
```

ਖਾਲੀ ਇਨਵੈਂਟਰੀ, ਗੁੰਮ ਜਾਂ ਨਾ ਪੜ੍ਹੀ ਜਾ ਸਕਣ ਵਾਲੀ ਫ਼ਾਈਲ ਅਤੇ ਬਿਨਾਂ ਰਿਕਾਰਡਾਂ ਵਾਲੀ ਲਾਈਫ਼ਸਾਈਕਲ ਫ਼ਾਈਲ ਵੀ
ਚਲਾਇਆ ਨਹੀਂ ਗਿਆ ਮੰਨੀਆਂ ਜਾਂਦੀਆਂ ਹਨ, ਕਿਉਂਕਿ ਕੁਝ ਵੀ ਜਾਂਚਿਆ ਨਹੀਂ ਗਿਆ।

### ਨਤੀਜਾ ਪੜ੍ਹੋ

JSON ਵਿੱਚ ਹਰੇਕ ਨਮੂਨੇ ਲਈ ਇੱਕ ਸਮੀਖਿਆ ਰਿਕਾਰਡ `review_records` ਸੂਚੀ ਵਿੱਚ ਮਿਲਦਾ ਹੈ।
ਰਿਕਾਰਡ ਨੂੰ ਪੁੱਲ ਰਿਕਵੈਸਟ ਵਿੱਚ ਪੇਸਟ ਕਰੋ।

| ਸਮੀਖਿਆ-ਰਿਕਾਰਡ ਖੇਤਰ | JSON ਕੁੰਜੀ |
|---|---|
| ਨਮੂਨੇ ਦਾ ਪਾਥ | `sample_path` |
| ਮਾਡਲ ਅਤੇ ਵਰਜਨ | `model`, `version` ਅਤੇ `resolved_version` |
| ਟਿਕਾਣਾ | `location` ਅਤੇ `deployment_type` |
| ਪੜਾਅ | `stage` |
| ਦੋਵੇਂ ਮੀਲਪੱਥਰਾਂ ਲਈ ਸਬੂਤ | `deprecation.evidence` ਅਤੇ `retirement.evidence`, ਹਰੇਕ ਦੇ ਨਾਲ ਇਸ ਦਾ `date` ਅਤੇ `basis` (`exact` ਜਾਂ `lower_bound`) |
| ਸਰੋਤ | `sources` |
| UTC ਜਾਂਚ ਮਿਤੀ | `checked_utc` |
| ਸਮੀਖਿਅਕ | `reviewer` |
| ਕੱਟਆਫ਼ | `cutoff` |
| ਫ਼ੈਸਲਾ | `decision`, `rejection_kind` ਅਤੇ `reasons` |
| ਅਗਲੀ ਸਮੀਖਿਆ | `next_review`: ਹਵਾਲਾ ਮਿਤੀ ਤੋਂ ਇੱਕ ਮਹੀਨੇ ਬਾਅਦ, ਜਾਂ ਇਸ ਤੋਂ ਪਹਿਲਾਂ ਜੇ ਕੋਈ ਮੀਲਪੱਥਰ ਮਿਆਦ ਵਿੱਚ ਦਾਖ਼ਲ ਹੋਣ ਵਾਲਾ ਹੋਵੇ। ਸਿਰਫ਼ ਮਨਜ਼ੂਰ ਨਮੂਨੇ ਦੀ ਹੀ ਇਹ ਮਿਤੀ ਹੁੰਦੀ ਹੈ। |

ਉੱਪਰਲੇ ਪੱਧਰ ਦੀ ਕੁੰਜੀ `network_calls` ਹਮੇਸ਼ਾ `0`ਹੁੰਦੀ ਹੈ। ਇਹ ਇੱਕ ਅਟੱਲ ਮੁੱਲ ਹੈ,
ਮਾਪ ਨਹੀਂ: ਗਾਰਡ ਟੈਸਟ ਜਾਂਚਦੇ ਹਨ ਕਿ ਕੋਈ ਵੀ ਟੂਲ ਨੈੱਟਵਰਕਿੰਗ ਮੋਡੀਊਲ ਆਯਾਤ ਨਹੀਂ ਕਰਦਾ
ਅਤੇ ਰਨ ਕੋਈ ਸਾਕਟ ਨਹੀਂ ਖੋਲ੍ਹਦਾ।

### ਸਿਰਫ਼-ਪੜ੍ਹਨ ਵਾਲੇ ਢੰਗ ਨਾਲ ਡਾਟਾ ਇਕੱਠਾ ਕਰੋ

ਸਿਰਫ਼-ਪੜ੍ਹਨ ਵਾਲੇ ਸਰੋਤ ਵਰਤੋ ਅਤੇ ਉਹਨਾਂ ਦੇ ਨਾਮ `sources`:

- ਵਿੱਚ ਦਿਓ। Microsoft Learn ਉੱਤੇ ਮਾਡਲ ਰਿਟਾਇਰਮੈਂਟ ਕਾਰਜਕ੍ਰਮ ਅਤੇ ਰਿਟਾਇਰਮੈਂਟ ਨੀਤੀ:
  <https://learn.microsoft.com/azure/foundry/openai/concepts/model-retirement-schedule>
  ਅਤੇ
  <https://learn.microsoft.com/azure/foundry/openai/concepts/model-retirements>.
- ਖੇਤਰੀ ਮਾਡਲ ਸੂਚੀ (Models - List, API 2024-10-01)ਜੋ ਰਿਪੋਰਟ ਕਰਦੀ ਹੈ
  `lifecycleStatus` ਅਤੇ `deprecation.inference`, ਰਿਟਾਇਰਮੈਂਟ ਮਿਤੀ:
  <https://learn.microsoft.com/rest/api/aiservices/accountmanagement/models/list>.
  Azure CLI ਕਵੈਰੀ `az cognitiveservices model list --location <region>`
  ਖੇਤਰੀ ਮਾਡਲ ਮੈਟਾਡਾਟਾ ਪੜ੍ਹਦੀ ਹੈ। ਇਸ ਦਾ ਆਉਟਪੁੱਟ ਰੂਪ ਇਸ
  ਟੂਲ ਲਈ ਤਸਦੀਕ ਨਹੀਂ ਕੀਤਾ ਗਿਆ, ਇਸ ਲਈ ਮੁੱਲ ਹੱਥੀਂ JSON ਵਿੱਚ ਨਕਲ ਕਰੋ ਅਤੇ ਕਮਾਂਡ ਨੂੰ
  ਸਰੋਤ ਵਜੋਂ ਨਾਮ ਦਿਓ।

Learn ਦੀਆਂ ਇਜਾਜ਼ਤਾਂ ਬਾਰੇ ਹਵਾਲੇ ਮੁਤਾਬਕ, ਮਾਡਲਾਂ ਦੀ ਸੂਚੀ ਬਣਾਉਣ ਲਈ
`Microsoft.CognitiveServices/locations/models/read` ਅਤੇ ਡਿਪਲੌਇਮੈਂਟਾਂ ਦੀ ਸੂਚੀ ਬਣਾਉਣ ਲਈ
ਦੀ ਲੋੜ ਹੈ `Microsoft.CognitiveServices/accounts/deployments/read`. ਬਿਲਟ-ਇਨ
Reader ਭੂਮਿਕਾ ਕੋਲ ਕੰਟਰੋਲ ਪਲੇਨ ਉੱਤੇ `*/read` ਹੈ, ਇਸ ਲਈ ਇਹ ਦੋਵਾਂ ਨੂੰ ਕਵਰ ਕਰਦੀ ਹੈ। ਇਹ ਜਾਣਕਾਰੀ
ਦਸਤਾਵੇਜ਼ ਤੋਂ ਲਈ ਗਈ ਹੈ; ਇਸ ਨੂੰ ਸਬਸਕ੍ਰਿਪਸ਼ਨ ਉੱਤੇ ਚਲਾ ਕੇ ਨਹੀਂ ਦੇਖਿਆ ਗਿਆ।

ਇਨ੍ਹਾਂ ਫ਼ਾਈਲਾਂ ਵਿੱਚ ਕਦੇ ਵੀ ਕੁੰਜੀਆਂ, ਟੋਕਨ, ਟੈਨੈਂਟ ਜਾਂ ਸਬਸਕ੍ਰਿਪਸ਼ਨ ID ਜਾਂ ਐਂਡਪੌਇੰਟ ਨਾ ਪਾਓ।
ਟੈਸਟ GUID, Azure ਸਰੋਤ ਪਾਥ ਅਤੇ
ਐਂਡਪੌਇੰਟ ਹੋਸਟ ਨਾਮ, ਬੇਅਰਰ ਟੋਕਨ, ਕੁੰਜੀ ਵਰਗੀਆਂ ਸਤਰਾਂ ਅਤੇ ਯੂਜ਼ਰ-ਪ੍ਰੋਫ਼ਾਈਲ ਪਾਥਾਂ ਲਈ ਇਸ ਫੋਲਡਰ ਦੀਆਂ ਫ਼ਾਈਲਾਂ ਸਕੈਨ ਕਰਦੇ ਹਨ,
ਪਰ ਉਹ ਤੁਹਾਡੀਆਂ ਆਪਣੀਆਂ ਫ਼ਾਈਲਾਂ ਸਕੈਨ ਨਹੀਂ ਕਰ ਸਕਦੇ।

### ਸਾਂਝੇ ਡਿਪਲੌਇਮੈਂਟ ਦੀ ਜਾਂਚ ਕਰੋ (ਸਿਖਿਆਰਥੀ)

ਸਾਂਝਾ ਡਿਪਲੌਇਮੈਂਟ ਉਹ ਹੁੰਦਾ ਹੈ ਜਿਸ ਤੱਕ ਕਲਾਸ ਕਿਸੇ ਪ੍ਰੋਜੈਕਟ ਕਨੈਕਸ਼ਨ ਜਾਂ
ਗੇਟਵੇ ਰਾਹੀਂ ਪਹੁੰਚਦੀ ਹੈ। ਇਹ ਕਦਮ ਸਿਰਫ਼ ਮੈਟਾਡਾਟਾ ਪੜ੍ਹਦੇ ਹਨ:

1. ਡਿਪਲੋਇਮੈਂਟ ਦਾ ਮਾਡਲ ਨਾਮ, ਵਰਜਨ ਅਤੇ ਪ੍ਰਕਾਸ਼ਕ ਪੜ੍ਹੋ (`properties.model`),
   ਇਸ ਦਾ SKU (`sku.name`) ਅਤੇ ਇਸ ਦਾ ਅੱਪਗ੍ਰੇਡ ਵਿਕਲਪ (`properties.versionUpgradeOption`).
   Deployments - List ਹਵਾਲਾ (API 2024-10-01) ਦਾ ਵੇਰਵਾ ਦਿੰਦਾ ਹੈ:
   <https://learn.microsoft.com/rest/api/aiservices/accountmanagement/deployments/list>.
   ਡਿਪਲੋਇਮੈਂਟਾਂ ਦੀ ਸੂਚੀ ਬਣਾਉਣ ਵਾਲੀ Azure CLI ਕਮਾਂਡ ਦੀ ਇੱਥੇ ਜਾਂਚ ਨਹੀਂ ਕੀਤੀ ਗਈ।
2. ਇੱਕ ਇਨਵੈਂਟਰੀ ਐਂਟਰੀ ਲਿਖੋ। `deployment_type` SKU ਦਾ ਨਾਮ ਹੈ।
   ਜਿਸ ਵਰਜਨ ਦੀ ਤੁਸੀਂ ਸਮੀਖਿਆ ਕੀਤੀ ਸੀ, ਉਹ `version` ਅਤੇ ਡਿਪਲੋਇਮੈਂਟ ਹੁਣ ਜੋ ਵਰਜਨ ਦਿੰਦਾ ਹੈ, ਉਹ
   ਵਿੱਚ ਲਿਖੋ `resolved_version`; ਮੇਲ ਨਾ ਹੋਣ 'ਤੇ ਇਹ ਰੱਦ ਹੋ ਜਾਂਦਾ ਹੈ। ਅੱਪਗ੍ਰੇਡ ਨੀਤੀ ਲਾਜ਼ਮੀ ਤੌਰ 'ਤੇ ਹੋਣੀ ਚਾਹੀਦੀ ਹੈ
   `NoAutoUpgrade`: `OnceNewDefaultVersionAvailable` ਅਤੇ
   `OnceCurrentVersionExpired` ਡਿਪਲੋਇਮੈਂਟ ਨੂੰ ਕਿਸੇ ਹੋਰ ਵਰਜਨ 'ਤੇ ਲੈ ਜਾ ਸਕਦਾ ਹੈ, ਅਤੇ
   ਸਪਸ਼ਟ ਵਰਜਨ ਤੋਂ ਬਿਨਾਂ ਡਿਪਲੋਇਮੈਂਟ ਨੂੰ ਇੱਕ ਡਿਫਾਲਟ ਵਰਜਨ ਮਿਲਦਾ ਹੈ ਜੋ ਬਦਲ ਸਕਦਾ ਹੈ।
3. ਲੁਕੀਆਂ ਨਿਰਭਰਤਾਵਾਂ ਦੀ ਸੂਚੀ ਬਣਾਓ (ਗ੍ਰੇਡਰ, ਟੂਲ ਮਾਡਲ, ਏਜੰਟ ਪਰਿਭਾਸ਼ਾਵਾਂ,
   ਰਾਊਟਰਾਂ) ਵਜੋਂ `dependencies`.
4. ਜਦੋਂ ਕੋਈ ਪ੍ਰੋਜੈਕਟ ਕਨੈਕਸ਼ਨ ਜਾਂ ਗੇਟਵੇ ਮਾਡਲ ਤੋਂ ਪਹਿਲਾਂ ਹੋਵੇ, ਤਾਂ ਜਾਂਚੋ
   ਕਨੈਕਸ਼ਨ ਦੇ ਦੋਵੇਂ ਸਿਰੇ ਅਤੇ ਅਸਲ ਬੈਕਐਂਡ ਵਰਜਨ। ਕੰਮ ਕਰਦਾ ਕਨੈਕਸ਼ਨ ਮਾਡਲ ਦੀ
   ਮਨਜ਼ੂਰੀ ਨਹੀਂ ਹੁੰਦਾ।
5. ਕਿਸੇ ਵੀ ਵਰਜਨ, ਖੇਤਰ ਜਾਂ SKU ਦੀ ਤਬਦੀਲੀ ਤੋਂ ਬਾਅਦ, ਪ੍ਰਦਾਤਾ ਦੀ
   ਸੂਚਨਾ ਤੋਂ ਬਾਅਦ ਅਤੇ ਹਰ ਮਹੀਨੇ ਪ੍ਰੀਫਲਾਈਟ ਮੁੜ ਚਲਾਓ।

## Foundry Local ਪ੍ਰੀਫਲਾਈਟ

### ਇਹ ਕੀ ਜਾਂਚਦਾ ਹੈ

ਜਾਂਚਾਂ ਇਸ ਕ੍ਰਮ ਵਿੱਚ ਚਲਦੀਆਂ ਹਨ। Python ਅਤੇ SDK ਵਾਤਾਵਰਣ ਤੋਂ ਆਉਂਦੇ ਹਨ,
ਕੈਟਾਲਾਗ ਦੀ ਜਾਂਚ ਦੋ ਸੰਭਾਲੀਆਂ ਕੈਟਾਲਾਗ ਫਾਈਲਾਂ ਤੋਂ ਅਤੇ ਪ੍ਰੋਬ ਲਾਈਵ ਰਨ ਤੋਂ ਹੁੰਦੀ ਹੈ:

1. Python 3.11 ਤੋਂ 3.14 ਤੱਕ ਹੈ, ਜੋ ਪਿੰਨ ਕੀਤੇ SDK ਦੀ ਸੀਮਾ ਹੈ।
2. ਇੰਸਟਾਲ ਕੀਤਾ `foundry-local-sdk` ਬਿਲਕੁਲ ਪਿੰਨ ਕੀਤੀ ਰਿਲੀਜ਼ ਹੈ।
3. ਅਲਿਆਸ ਕੈਟਾਲਾਗ ਵਿੱਚ ਹੈ। ਇਸ ਦੀ ਥਾਂ ਕੋਈ ਹੋਰ ਮਾਡਲ ਨਹੀਂ ਵਰਤਿਆ ਜਾਂਦਾ।
4. ਅਲਿਆਸ ਅਤੇ ਇਸ ਦਾ CPU ਰੂਪ `Public` ਸਰੋਤ ਤੋਂ ਆਉਂਦੇ ਹਨ, ਜਿਸ ਕੋਲ
   `apache-2.0` ਜਾਂ `MIT` ਲਾਇਸੈਂਸ ਹੁੰਦਾ ਹੈ, ਅਤੇ CPU ਰੂਪ ਵਿੱਚ ਡਾਊਨਲੋਡ ਆਕਾਰ ਦਰਜ ਹੁੰਦਾ ਹੈ।
   ਆਕਾਰ ਦੀ ਜਾਣਕਾਰੀ ਦਿੱਤੀ ਜਾਂਦੀ ਹੈ ਤਾਂ ਜੋ ਸਿਖਿਆਰਥੀ ਕਿਸੇ ਵੀ ਡਾਊਨਲੋਡ ਤੋਂ ਪਹਿਲਾਂ ਇਸ ਨੂੰ ਦੇਖ ਸਕੇ।
5. ਏਜੰਟ ਪਾਠ ਲਈ ਲਾਜ਼ਮੀ ਹੈ ਕਿ ਕੈਟਾਲਾਗ ਦਾ tool-calling ਫਲੈਗ true ਹੋਵੇ। false ਫਲੈਗ
   ਅਤੇ ਕੈਟਾਲਾਗ ਵਿੱਚ ਦਰਜ ਨਾ ਕੀਤਾ ਗਿਆ ਫਲੈਗ, ਦੋਵੇਂ ਅਯੋਗ ਹਨ।
6. ਪ੍ਰੋਬ ਪਾਸ ਹੁੰਦੀ ਹੈ। ਮਾਡਲ ਨੂੰ ਉਸ ਦੇ ਕੰਮ ਦੇ ਆਧਾਰ 'ਤੇ ਮਨਜ਼ੂਰੀ ਮਿਲਦੀ ਹੈ, ਫਲੈਗ ਦੇ ਆਧਾਰ 'ਤੇ ਨਹੀਂ: ਮਾਡਲ
   ਫਲੈਗ ਨੂੰ true ਦੱਸ ਕੇ ਵੀ ਟੂਲ ਰਾਊਂਡ ਟ੍ਰਿਪ ਵਿੱਚ ਅਸਫਲ ਹੋ ਸਕਦਾ ਹੈ। ਚੈਟ ਪਾਠ
   ਲਈ ਛੋਟਾ ਜਵਾਬ ਅਤੇ ਏਜੰਟ ਪਾਠ ਲਈ ਟੂਲ ਰਾਊਂਡ ਟ੍ਰਿਪ ਲਾਜ਼ਮੀ ਹੈ।

ਇਸ ਤੋਂ ਬਿਨਾਂ `--live` ਕੋਈ ਪ੍ਰੋਬ ਨਹੀਂ ਹੁੰਦੀ, ਇਸ ਲਈ ਸਭ ਤੋਂ ਵਧੀਆ ਨਤੀਜਾ NOT EXECUTED ਹੁੰਦਾ ਹੈ
(`probe_not_run`ਜਾਂ `sdk_not_installed` ਜਦੋਂ SDK ਮੌਜੂਦ ਨਾ ਹੋਵੇ)। ਸਿਰਫ਼ ਪਾਸ ਹੋਈ
ਪ੍ਰੋਬ ਨੂੰ ACCEPTED ਮੰਨਿਆ ਜਾਂਦਾ ਹੈ। ਰੱਦ ਹੋਣ ਦਾ ਕਾਰਨ ਹਮੇਸ਼ਾ NOT EXECUTED ਦੇ ਕਾਰਨ ਨਾਲੋਂ ਪ੍ਰਮੁੱਖ ਹੁੰਦਾ ਹੈ, ਅਤੇ ਦੋਵੇਂ
ਦਰਜ ਕੀਤੇ ਜਾਂਦੇ ਹਨ।

ਇੱਥੇ ਗੁੰਮ ਅਲਿਆਸ ਨੂੰ ਰੱਦ ਕੀਤਾ ਜਾਂਦਾ ਹੈ। ਪਾਠ ਵਿੱਚ, ਰਨ ਸਮੇਂ ਕੋਡ ਵਿੱਚ ਅਲਿਆਸ ਹੱਲ ਕਰੋ
ਅਤੇ ਸਪਸ਼ਟ ਸੁਨੇਹੇ ਨਾਲ ਅੱਗੇ ਨਾ ਵਧੋ; ਕਦੇ ਵੀ ਕਿਸੇ ਹੋਰ ਮਾਡਲ ਦੀ ਥਾਂ ਨਾ ਵਰਤੋ।

### ਕੈਟਾਲਾਗ ਸੰਭਾਲੋ

ਇਹ ਟੂਲ Foundry Local CLI ਤੋਂ ਸੰਭਾਲੀਆਂ ਦੋ ਫਾਈਲਾਂ ਵਿੱਚੋਂ ਕੈਟਾਲਾਗ ਪੜ੍ਹਦਾ ਹੈ:

```powershell
foundry model list -o json | Out-File -Encoding utf8 aliases.json
foundry model list --variants -o json | Out-File -Encoding utf8 variants.json
```

ਉਸ CLI ਦਾ ਪਹਿਲਾ ਰਨ Foundry Local ਸੇਵਾ ਸ਼ੁਰੂ ਕਰਦਾ ਹੈ ਅਤੇ ਸੰਭਵ ਹੈ ਕਿ
ਐਗਜ਼ਿਕਿਊਸ਼ਨ ਪ੍ਰਦਾਤਾ ਡਾਊਨਲੋਡ ਕਰੇ। ਪ੍ਰੀਫਲਾਈਟ ਕਦੇ CLI ਨਹੀਂ ਚਲਾਉਂਦੀ। Windows PowerShell 5.1
ਜਦੋਂ ਤੁਸੀਂ `>`ਨਾਲ ਰੀਡਾਇਰੈਕਟ ਕਰਦੇ ਹੋ, UTF-16 ਲਿਖਦਾ ਹੈ; ਟੂਲ ਸਿਰਫ਼ UTF-8 ਪੜ੍ਹਦਾ ਹੈ ਅਤੇ
`catalog_unreadable` ਅੰਦਾਜ਼ਾ ਲਗਾਉਣ ਦੀ ਥਾਂ ਇਹ ਰਿਪੋਰਟ ਕਰਦਾ ਹੈ।

### ਇਸ ਨੂੰ ਚਲਾਓ

ਉਸ ਅਲਿਆਸ 'ਤੇ ਏਜੰਟ ਪਾਠ ਜਿਸ ਦਾ ਕੈਟਾਲਾਗ ਫਲੈਗ false ਹੈ:

```powershell
python etc/model-preflight/foundry_local_preflight.py --alias qwen3-embedding-0.6b --lesson agent --catalog-aliases etc/model-preflight/fixtures/foundry_local/aliases.json --catalog-variants etc/model-preflight/fixtures/foundry_local/variants.json
```

```text
Foundry Local preflight: alias qwen3-embedding-0.6b, agent lesson, checked 2026-12-11 (UTC)
  CPU variant qwen3-embedding-0.6b-generic-cpu:1, download 495 MB, licence apache-2.0, tool flag False
  - tool_flag_false: the catalog says this alias does not support tool calling
  - NOT EXECUTED, sdk_not_installed: foundry-local-sdk is not installed, so there is no Foundry Local here.
Decision: REJECTED
```

ਜਾਂਚ ਦੀ ਮਿਤੀ UTC ਵਿੱਚ ਅੱਜ ਦੀ ਤਾਰੀਖ ਹੈ। ਇਸ ਮਸ਼ੀਨ 'ਤੇ Foundry Local ਨਹੀਂ ਹੈ, ਇਸ ਲਈ
ਰੱਦ ਹੋਣਾ NOT EXECUTED ਕਾਰਨ ਦੇ ਨਾਲ ਦਰਜ ਹੈ। ਉਹ ਅਲਿਆਸ ਜੋ
Foundry Local ਤੋਂ ਬਿਨਾਂ ਮਸ਼ੀਨ 'ਤੇ ਕੈਟਾਲਾਗ ਦੀਆਂ ਸਾਰੀਆਂ ਜਾਂਚਾਂ ਪਾਸ ਕਰਦਾ ਹੈ, NOT EXECUTED ਹੁੰਦਾ ਹੈ, ਜੋ
ਕਦੇ ਵੀ ਅਸਫਲਤਾ ਨਹੀਂ ਅਤੇ ਕਦੇ ਵੀ ਡਾਊਨਲੋਡ ਨਹੀਂ ਹੁੰਦਾ:

```powershell
python etc/model-preflight/foundry_local_preflight.py --alias qwen2.5-0.5b --lesson agent --catalog-aliases etc/model-preflight/fixtures/foundry_local/aliases.json --catalog-variants etc/model-preflight/fixtures/foundry_local/variants.json
```

```text
Foundry Local preflight: alias qwen2.5-0.5b, agent lesson, checked 2026-12-11 (UTC)
  CPU variant qwen2.5-0.5b-instruct-generic-cpu:4, download 822 MB, licence apache-2.0, tool flag True
  - NOT EXECUTED, sdk_not_installed: foundry-local-sdk is not installed, so there is no Foundry Local here.
Decision: NOT EXECUTED. Nothing was proven and nothing was downloaded.
```

### Python ਅਤੇ SDK

| Python | ਇੰਸਟਾਲ ਕੀਤਾ SDK | ਨਤੀਜਾ |
|---|---|---|
| 3.11 ਤੋਂ 3.14 | `foundry-local-sdk` 2.4.1 | ਕੈਟਾਲਾਗ ਦੀਆਂ ਜਾਂਚਾਂ ਜਾਰੀ ਰੱਖੋ। |
| 3.11 ਤੋਂ 3.14 | ਕੋਈ ਹੋਰ ਵਰਜਨ | REJECTED, `sdk_outside_pin`. |
| 3.11 ਤੋਂ 3.14 | ਕੋਈ ਨਹੀਂ | NOT EXECUTED, `sdk_not_installed`. |
| 3.15 ਜਾਂ ਇਸ ਤੋਂ ਬਾਅਦ, ਜਾਂ 3.11 ਤੋਂ ਘੱਟ | ਕੁਝ ਵੀ | REJECTED, `python_version_unsupported`. |

ਪਾਠ ਦੀ requirements ਵਿੱਚ SDK ਨੂੰ ਇਸ ਤਰ੍ਹਾਂ ਪਿੰਨ ਕਰੋ:

```text
foundry-local-sdk==2.4.1; python_version < "3.15"
```

2.4.1 ਅਤੇ 2.5.0 ਵ੍ਹੀਲ `Requires-Python: <3.15,>=3.11`ਘੋਸ਼ਿਤ ਕਰਦੇ ਹਨ।
ਮਾਰਕਰ ਤੋਂ ਬਿਨਾਂ, Python 3.15 'ਤੇ pip ਚੁੱਪਚਾਪ ਪੁਰਾਣੀ 1.2.x ਲਾਈਨ ਚੁਣ ਲੈਂਦਾ ਹੈ (1.2.4
ਮਿਲਿਆ) ਅਸਫਲ ਹੋਣ ਦੀ ਥਾਂ। ਇਸ ਨਾਲ pip ਸਪਸ਼ਟ ਤੌਰ 'ਤੇ ਅਸਫਲ ਹੁੰਦਾ ਹੈ। ਕਦੇ ਨਾ ਚਲਾਓ
`pip install foundry-local`: ਉਹ ਨਾਮ ਇੱਕ ਅਸੰਬੰਧਿਤ ਤੀਜੀ-ਧਿਰ ਦਾ ਪਲੇਸਹੋਲਡਰ ਹੈ।
ਆਪਣੀ ਸੰਸਥਾ ਦੇ ਮਨਜ਼ੂਰਸ਼ੁਦਾ ਪੈਕੇਜ ਸਰੋਤ ਤੋਂ ਇੰਸਟਾਲ ਕਰੋ। ਪ੍ਰੀਫਲਾਈਟ
pip ਨਾਲੋਂ ਵਧੇਰੇ ਸਖ਼ਤ ਹੈ `==`: ਪ੍ਰੀ-ਰਿਲੀਜ਼, ਪੋਸਟ-ਰਿਲੀਜ਼ ਜਾਂ ਸਥਾਨਕ ਵਰਜਨ, ਜਿਵੇਂ
`2.4.1+cpu` ਹੈ `sdk_outside_pin`.

ਪਿੰਨ ਚੁਣੇ ਜਾਣ ਸਮੇਂ ਦਰਜ ਕੀਤੇ ਸਮੋਕ ਟੈਸਟਾਂ ਵਿੱਚ ਦਿਖਾਇਆ ਗਿਆ ਕਿ ਅਧਿਕਾਰਤ weather tool
ਨਾਲ ਸਹੀ ਜਵਾਬ ਦੇ ਰਿਹਾ ਸੀ `qwen2.5-0.5b` SDK 2.2.1, 2.3.0, 2.3.1, 2.4.0
ਅਤੇ 2.4.1 'ਤੇ, ਅਤੇ SDK 2.5.0 ਨੇ ਇਸਨੂੰ ਰੱਦ ਕਰ ਦਿੱਤਾ। ਪਿੰਨ ਬਦਲਣ ਤੋਂ ਪਹਿਲਾਂ
ਲਾਈਵ ਪ੍ਰੋਬ ਚਲਾਓ।

### ਲਾਈਵ ਪ੍ਰੋਬ

```powershell
python etc/model-preflight/foundry_local_preflight.py --alias qwen2.5-0.5b --lesson agent --live
```

ਦੇ ਨਾਲ `--live` ਅਤੇ ਕੈਟਾਲਾਗ ਫਾਈਲਾਂ ਨਾ ਹੋਣ 'ਤੇ, ਅਲਿਆਸ ਅਤੇ ਰੂਪਾਂ ਦੀਆਂ ਸੂਚੀਆਂ
ਇੰਸਟਾਲ ਕੀਤੇ SDK ਤੋਂ ਆਉਂਦੀਆਂ ਹਨ। ਜਦੋਂ ਦੋਵੇਂ ਕੈਟਾਲਾਗ ਫਾਈਲਾਂ ਮੌਜੂਦ ਹੋਣ, ਤਾਂ ਫਾਈਲਾਂ ਕੈਟਾਲਾਗ ਦਿੰਦੀਆਂ ਹਨ ਅਤੇ SDK
ਸਿਰਫ਼ ਪ੍ਰੋਬ ਲਈ ਵਰਤਿਆ ਜਾਂਦਾ ਹੈ। `--cache-dir` SDK ਨੂੰ ਮਾਡਲ ਕੈਸ਼ ਵੱਲ ਨਿਰਦੇਸ਼ਿਤ ਕਰਦਾ ਹੈ।

- ਰੂਪ ਪਹਿਲਾਂ ਹੀ ਸਥਾਨਕ ਕੈਸ਼ ਵਿੱਚ ਹੋਣਾ ਚਾਹੀਦਾ ਹੈ। ਕੈਸ਼ ਵਿੱਚ ਨਾ ਹੋਣ ਵਾਲਾ ਰੂਪ
  ਛੱਡਿਆ (NOT EXECUTED, `probe_skipped`) ਅਤੇ ਕਦੇ ਡਾਊਨਲੋਡ ਨਹੀਂ ਕੀਤਾ ਜਾਂਦਾ।
- ਚੈਟ ਪਾਠ 1 ਤੋਂ 40 ਸ਼ਬਦਾਂ ਦੇ ਜਵਾਬ ਨਾਲ ਪਾਸ ਹੁੰਦਾ ਹੈ।
- ਏਜੰਟ ਪਾਠ ਸਿਰਫ਼ ਪੜ੍ਹਨ ਵਾਲੇ ਟੂਲ ਨਾਲ ਰਾਊਂਡ ਟ੍ਰਿਪ ਪਾਸ ਕਰਦਾ ਹੈ,
  `lookup_course_topic`: ਮਾਡਲ ਨੂੰ ਟੂਲ ਕਾਲ ਕਰਨਾ, ਸਹੀ ਨਾਮ ਅਤੇ
  ਵੈਧ ਆਰਗੂਮੈਂਟ ਵਰਤਣੇ, ਲੁੱਕਅੱਪ ਵਿੱਚ ਵਿਸ਼ਾ ਲੱਭਣਾ ਅਤੇ ਅੰਤਿਮ ਜਵਾਬ ਵਿੱਚ
  ਨਤੀਜਾ ਵਰਤਣਾ ਲਾਜ਼ਮੀ ਹੈ।
- ਪ੍ਰੋਬ ਦੀ ਗਲਤੀ ਦਾ ਪਾਠ 500 ਅੱਖਰਾਂ ਤੱਕ ਕੱਟਿਆ ਜਾਂਦਾ ਹੈ। ਇਸ ਵਿੱਚ ਸਥਾਨਕ ਪਾਥ ਹੋ ਸਕਦੇ ਹਨ, ਇਸ ਲਈ
  ਸਾਂਝਾ ਕਰਨ ਤੋਂ ਪਹਿਲਾਂ ਇਸਨੂੰ ਪੜ੍ਹੋ।
- ਪ੍ਰੀਫਲਾਈਟ SDK ਦੇ ਉਹ ਫੰਕਸ਼ਨ ਕਦੇ ਨਹੀਂ ਚਲਾਉਂਦੀ ਜੋ ਮਾਡਲ ਜਾਂ
  ਐਗਜ਼ਿਕਿਊਸ਼ਨ ਪ੍ਰਦਾਤਾ ਡਾਊਨਲੋਡ ਕਰਦੇ ਹਨ, ਮਾਡਲ ਰਜਿਸਟਰ ਕਰਦੇ ਹਨ ਜਾਂ ਵੈੱਬ ਸੇਵਾ ਸ਼ੁਰੂ ਕਰਦੇ ਹਨ। ਜੇ
  ਕੋਡ ਵਿੱਚ ਇਹਨਾਂ ਵਿੱਚੋਂ ਕੋਈ ਨਾਮ ਆਉਂਦਾ ਹੈ ਤਾਂ ਟੈਸਟ ਅਸਫਲ ਹੁੰਦਾ ਹੈ।
- ਲਾਈਵ ਪਾਥ ਅਸਲ SDK ਨਾਲ ਨਹੀਂ ਚਲਾਇਆ ਗਿਆ। ਇਸ ਫਾਈਲ ਦਾ ਅੰਤ ਵੇਖੋ।

### ਸਥਾਨਕ ਮਾਡਲ ਜੀਵਨ-ਚੱਕਰ

Foundry Local ਦੇ ਜੀਵਨ-ਚੱਕਰ ਜਾਂ ਰਿਟਾਇਰਮੈਂਟ ਨੀਤੀ ਬਾਰੇ ਕੋਈ ਜਾਣਕਾਰੀ ਨਹੀਂ ਮਿਲੀ। ਪੁਲ ਰਿਕਵੈਸਟ ਵਿੱਚ
ਜਾਂਚੀ ਤਾਰੀਖ ਅਤੇ ਸਰੋਤਾਂ ਸਮੇਤ "ਕੋਈ ਸੂਚਨਾ ਨਹੀਂ ਮਿਲੀ" ਦਰਜ ਕਰੋ, ਅਤੇ
ਪ੍ਰਕਾਸ਼ਨ ਤੋਂ ਪਹਿਲਾਂ ਅਤੇ ਹਰ ਮਹੀਨੇ ਮੁੜ ਜਾਂਚੋ। ਪ੍ਰੀਫਲਾਈਟ ਇਹ ਤੁਹਾਡੇ ਲਈ ਨਹੀਂ ਕਰ ਸਕਦੀ।
ਇਹ ਸਿਰਫ਼ ਇਹ ਦੇਖ ਸਕਦੀ ਹੈ ਕਿ ਕੋਈ ਅਲਿਆਸ ਕੈਟਾਲਾਗ ਵਿੱਚੋਂ ਹਟ ਗਿਆ ਹੈ (`alias_missing`).

ਇੱਕ `phi-3` ਅਲਿਆਸ ਇਹ ਚੇਤਾਵਨੀ ਜੋੜਦਾ ਹੈ `older_family`: ਨਵੇਂ
ਨਮੂਨਿਆਂ ਵਿੱਚ ਨਵੇਂ ਪਰਿਵਾਰ ਨੂੰ ਤਰਜੀਹ ਦਿਓ। ਇਹ ਨਵੀਂਪਣ ਦੀ ਤਰਜੀਹ ਹੈ, ਰਿਟਾਇਰਮੈਂਟ ਦੀ ਸੂਚਨਾ ਨਹੀਂ; ਅਤੇ ਚੇਤਾਵਨੀ
ਫੈਸਲਾ ਕਦੇ ਨਹੀਂ ਬਦਲਦੀ।

## ਨਿਯਮ ਅਤੇ ਉਨ੍ਹਾਂ ਦੇ ਟੈਸਟ

ਹਰ ਨਿਯਮ, NOT EXECUTED ਕਾਰਨ ਅਤੇ ਚੇਤਾਵਨੀ ਦਾ ਇੱਕ ਟੈਸਟ ਹੈ, ਜਿਸ ਦਾ ਨਾਮ `test_` ਅਤੇ ਇਸ ਦਾ
ਕੋਡ ਹੈ। `tests/test_guards.py` ਵਿੱਚ ਗਾਰਡ ਟੈਸਟ
ਉਦੋਂ ਅਸਫਲ ਹੁੰਦਾ ਹੈ ਜਦੋਂ ਇਹ ਸਾਰਣੀਆਂ ਅਤੇ

### ਕੋਡ ਵਿੱਚ ਅਸਹਿਮਤੀ ਹੋਵੇ।

| ਜੀਵਨ-ਚੱਕਰ ਦੇ ਨਿਯਮ | ਨਿਯਮ | ਕਿਸਮ | ਅਰਥ |
|---|---|---|---|
| `inventory_incomplete` | ਟੈਸਟ | ਅਣ-ਤਸਦੀਕਸ਼ੁਦਾ | `LifecycleRuleTests.test_inventory_incomplete` |
| `version_not_exact` | ਨਮੂਨੇ ਦਾ ਪਾਥ, ਮਾਡਲ, ਟਿਕਾਣਾ ਜਾਂ ਡਿਪਲੋਇਮੈਂਟ ਕਿਸਮ ਗੁੰਮ ਹੈ। | ਅਣ-ਤਸਦੀਕਸ਼ੁਦਾ | `LifecycleRuleTests.test_version_not_exact` |
| `alias_moved_version` | ਵਰਜਨ ਖਾਲੀ ਹੈ, latest, default ਜਾਂ auto ਹੈ; ਇਹ ਸਮੀਖਿਆ ਕੀਤਾ ਗਿਆ ਸਹੀ ਵਰਜਨ ਨਹੀਂ। | ਬਾਹਰ ਰੱਖਿਆ | `LifecycleRuleTests.test_alias_moved_version` |
| `upgrade_policy_not_pinned` | ਡਿਪਲੋਇਮੈਂਟ ਵਿੱਚ ਸਮੀਖਿਆ ਕੀਤੇ ਵਰਜਨ ਤੋਂ ਵੱਖਰਾ ਵਰਜਨ ਹੈ। | ਬਾਹਰ ਰੱਖਿਆ | `LifecycleRuleTests.test_upgrade_policy_not_pinned` |
| `upgrade_policy_missing` | ਅੱਪਗ੍ਰੇਡ ਨੀਤੀ ਡਿਪਲੋਇਮੈਂਟ ਨੂੰ ਕਿਸੇ ਹੋਰ ਵਰਜਨ 'ਤੇ ਲੈ ਜਾ ਸਕਦੀ ਹੈ। | ਅਣ-ਤਸਦੀਕਸ਼ੁਦਾ | `LifecycleRuleTests.test_upgrade_policy_missing` |
| `no_lifecycle_record` | ਕੋਈ ਅੱਪਗ੍ਰੇਡ ਨੀਤੀ ਦਰਜ ਨਹੀਂ ਹੈ। | ਅਣ-ਤਸਦੀਕਸ਼ੁਦਾ | `LifecycleRuleTests.test_no_lifecycle_record` |
| `wrong_region` | ਮਾਡਲ ਅਤੇ ਵਰਜਨ ਲਈ ਕੋਈ ਜੀਵਨ-ਚੱਕਰ ਰਿਕਾਰਡ ਨਹੀਂ ਹੈ। | ਅਣ-ਤਸਦੀਕਸ਼ੁਦਾ | `LifecycleRuleTests.test_wrong_region` |
| `wrong_deployment_type` | ਰਿਕਾਰਡ ਕਿਸੇ ਹੋਰ ਟਿਕਾਣੇ ਨਾਲ ਸਬੰਧਤ ਹਨ, ਇਸ ਲਈ ਇਸ ਟਿਕਾਣੇ ਲਈ ਕੋਈ ਸਬੂਤ ਨਹੀਂ। | ਅਣ-ਤਸਦੀਕਸ਼ੁਦਾ | `LifecycleRuleTests.test_wrong_deployment_type` |
| `contradictory_records` | ਰਿਕਾਰਡ ਕਿਸੇ ਹੋਰ ਡਿਪਲੋਇਮੈਂਟ ਕਿਸਮ ਨਾਲ ਸਬੰਧਤ ਹਨ, ਇਸ ਲਈ ਇਸ ਲਈ ਕੋਈ ਸਬੂਤ ਨਹੀਂ। | ਅਣ-ਤਸਦੀਕਸ਼ੁਦਾ | `LifecycleRuleTests.test_contradictory_records` |
| `stage_preview` | ਇੱਕੋ ਟਿਊਪਲ ਲਈ ਦੋ ਰਿਕਾਰਡ ਪੜਾਅ ਜਾਂ ਤਾਰੀਖਾਂ ਬਾਰੇ ਅਸਹਿਮਤ ਹਨ। | ਬਾਹਰ ਰੱਖਿਆ | `LifecycleRuleTests.test_stage_preview` |
| `stage_legacy` | ਪੜਾਅ ਪ੍ਰੀਵਿਊ ਹੈ। | ਬਾਹਰ ਰੱਖਿਆ | `LifecycleRuleTests.test_stage_legacy` |
| `stage_not_ga` | ਪੜਾਅ ਪੁਰਾਣਾ ਹੈ। | ਬਾਹਰ ਰੱਖਿਆ | `LifecycleRuleTests.test_stage_not_ga` |
| `stage_unrecognised` | ਪੜਾਅ ਘਟਾਇਆ ਜਾ ਰਿਹਾ ਹੈ, ਘਟਾਇਆ ਜਾ ਚੁੱਕਾ ਹੈ ਜਾਂ ਰਿਟਾਇਰ ਹੋ ਚੁੱਕਾ ਹੈ। | ਅਣ-ਤਸਦੀਕਸ਼ੁਦਾ (ਪੜਾਅ ਆਮ ਤੌਰ 'ਤੇ ਉਪਲਬਧ ਨਹੀਂ ਹੈ ਅਤੇ ਨਾ ਹੀ ਉਹਨਾਂ ਵਿੱਚੋਂ ਹੈ ਜਿਨ੍ਹਾਂ ਨੂੰ ਪ੍ਰੀਫਲਾਈਟ ਜਾਣਦੀ ਹੈ). | `LifecycleRuleTests.test_stage_unrecognised` |
| `unknown_deprecation_date` | ਜਿਵੇਂ Stable | ਅਣ-ਤਸਦੀਕਸ਼ੁਦਾ | `LifecycleRuleTests.test_unknown_deprecation_date` |
| `unknown_retirement_date` | ਅਵਮਾਨਨਾ ਦੀ ਤਾਰੀਖ ਗੁੰਮ ਹੈ ਜਾਂ ਤਾਰੀਖ ਵੈਧ ਨਹੀਂ ਹੈ। | ਅਣ-ਤਸਦੀਕਸ਼ੁਦਾ | `LifecycleRuleTests.test_unknown_retirement_date` |
| `deprecation_not_after_cutoff` | ਰਿਟਾਇਰਮੈਂਟ ਦੀ ਤਾਰੀਖ ਗੁੰਮ ਹੈ ਜਾਂ ਤਾਰੀਖ ਵੈਧ ਨਹੀਂ ਹੈ। | ਬਾਹਰ ਰੱਖਿਆ (ਅਵਮਾਨਨਾ ਕਟਆਫ਼ ਮਿਤੀ 'ਤੇ ਜਾਂ ਇਸ ਤੋਂ ਪਹਿਲਾਂ ਹੈ). | `LifecycleRuleTests.test_deprecation_not_after_cutoff` |
| `retirement_not_after_cutoff` | ਜਦੋਂ ਤਾਰੀਖ ਹੇਠਲੀ ਹੱਦ ਹੋਵੇ ਤਾਂ ਅਣ-ਤਸਦੀਕਸ਼ੁਦਾ | ਬਾਹਰ ਰੱਖਿਆ (ਰਿਟਾਇਰਮੈਂਟ ਕਟਆਫ਼ ਮਿਤੀ 'ਤੇ ਜਾਂ ਇਸ ਤੋਂ ਪਹਿਲਾਂ ਹੈ). | `LifecycleRuleTests.test_retirement_not_after_cutoff` |
| `lower_bound_not_applicable` | ਜਦੋਂ ਤਾਰੀਖ ਹੇਠਲੀ ਹੱਦ ਹੋਵੇ ਤਾਂ ਅਣ-ਤਸਦੀਕਸ਼ੁਦਾ | ਅਣ-ਤਸਦੀਕਸ਼ੁਦਾ | `LifecycleRuleTests.test_lower_bound_not_applicable` |
| `milestone_evidence_missing` | ਹੇਠਲੀ ਹੱਦ ਸਿਰਫ਼ ਪਬਲਿਕ ਕਲਾਊਡ ਅਤੇ ਅਜਿਹੇ ਮਾਡਲ ਲਈ ਵੈਧ ਹੈ ਜਿਸ ਨੂੰ ਫਾਈਨ-ਟਿਊਨ ਨਾ ਕੀਤਾ ਗਿਆ ਹੋਵੇ। | ਅਣ-ਤਸਦੀਕਸ਼ੁਦਾ | `LifecycleRuleTests.test_milestone_evidence_missing` |
| `sources_missing` | ਕਿਸੇ ਮੀਲ-ਪੱਥਰ ਦੇ ਸਬੂਤੀ ਪਾਠ ਵਿੱਚ ਇਹ ਨਹੀਂ ਦੱਸਿਆ ਗਿਆ ਕਿ ਉਸ ਦੀ ਤਾਰੀਖ ਕਿੱਥੋਂ ਆਈ। | ਅਣ-ਤਸਦੀਕਸ਼ੁਦਾ | `LifecycleRuleTests.test_sources_missing` |
| `check_date_invalid` | ਰਿਕਾਰਡ ਵਿੱਚ ਕੋਈ ਸਰੋਤ ਦਰਜ ਨਹੀਂ ਹੈ। | ਅਣ-ਤਸਦੀਕਸ਼ੁਦਾ | `LifecycleRuleTests.test_check_date_invalid` |
| `check_date_stale` | UTC ਜਾਂਚ ਦੀ ਤਾਰੀਖ ਗੁੰਮ ਹੈ, ਤਾਰੀਖ ਵੈਧ ਨਹੀਂ ਜਾਂ ਸੰਦਰਭ ਤਾਰੀਖ ਤੋਂ ਬਾਅਦ ਦੀ ਹੈ। | ਅਣ-ਤਸਦੀਕਸ਼ੁਦਾ | `LifecycleRuleTests.test_check_date_stale` |
| `ineligible_dependency` | ਜਾਂਚ ਸੰਦਰਭ ਤਾਰੀਖ ਨਾਲੋਂ ਇੱਕ ਕੈਲੰਡਰ ਮਹੀਨੇ ਤੋਂ ਵੀ ਵੱਧ ਪੁਰਾਣੀ ਹੈ। | ਬਾਹਰ ਰੱਖਿਆ, ਜਾਂ ਅਣ-ਤਸਦੀਕਸ਼ੁਦਾ ਜਦੋਂ ਨਿਰਭਰਤਾ (ਲੁਕੀ ਹੋਈ ਨਿਰਭਰਤਾ) ਗ੍ਰੇਡਰ, ਟੂਲ ਮਾਡਲ, ਏਜੰਟ ਪਰਿਭਾਸ਼ਾ, ਰਾਊਟਰ | `LifecycleRuleTests.test_ineligible_dependency` |

### ਨੇ ਉਹੀ ਨਿਯਮ ਪਾਸ ਨਹੀਂ ਕੀਤੇ।

| ਜੀਵਨ-ਚੱਕਰ: NOT EXECUTED | ਕਾਰਨ | ਕਿਸਮ | ਅਰਥ |
|---|---|---|---|
| `no_inventory` | ਟੈਸਟ | ਚਲਾਇਆ ਨਹੀਂ ਗਿਆ | `LifecycleNotExecutedTests.test_no_inventory` |
| `no_lifecycle_data` | ਇਨਵੈਂਟਰੀ ਵਿੱਚ ਕੋਈ ਭੇਜਿਆ ਗਿਆ ਨਮੂਨਾ ਦਰਜ ਨਹੀਂ ਹੈ, ਇਸ ਲਈ ਕੁਝ ਵੀ ਜਾਂਚਿਆ ਨਹੀਂ ਗਿਆ। | ਚਲਾਇਆ ਨਹੀਂ ਗਿਆ | `LifecycleNotExecutedTests.test_no_lifecycle_data` |
| `not_authenticated` | ਕੋਈ ਜੀਵਨ-ਚੱਕਰ ਰਿਕਾਰਡ ਨਹੀਂ ਹਨ, ਇਸ ਲਈ ਕਿਸੇ ਚੀਜ਼ ਦਾ ਸਬੂਤ ਨਹੀਂ ਦਿੱਤਾ ਜਾ ਸਕਦਾ। | ਚਲਾਇਆ ਨਹੀਂ ਗਿਆ | `LifecycleNotExecutedTests.test_not_authenticated` |
| `data_unreadable` | ਜੀਵਨ-ਚੱਕਰ ਡਾਟਾ ਸਾਈਨ ਇਨ ਕੀਤੇ ਬਿਨਾਂ ਨਿਰਯਾਤ ਕੀਤਾ ਗਿਆ ਸੀ; ਇਹ ਸਬੂਤ ਨਹੀਂ ਹੈ। | ਚਲਾਇਆ ਨਹੀਂ ਗਿਆ | `LifecycleNotExecutedTests.test_data_unreadable` |

### ਡਾਟਾ ਫਾਈਲ ਗੁੰਮ ਹੈ, UTF-8 JSON ਨਹੀਂ ਹੈ ਜਾਂ ਇਸ ਦਾ ਰੂਪ ਗਲਤ ਹੈ।

| Foundry Local ਦੇ ਨਿਯਮ | ਨਿਯਮ | ਕਿਸਮ | ਅਰਥ |
|---|---|---|---|
| `python_version_unsupported` | ਟੈਸਟ | ਰੱਦ ਕੀਤਾ | `FoundryLocalRuleTests.test_python_version_unsupported` |
| `sdk_outside_pin` | Python 3.11 ਤੋਂ 3.14 ਦੀ ਸੀਮਾ ਤੋਂ ਬਾਹਰ ਹੈ, ਜੋ ਪਿੰਨ ਕੀਤੇ SDK ਦੀ ਸੀਮਾ ਹੈ। | ਰੱਦ ਕੀਤਾ | `FoundryLocalRuleTests.test_sdk_outside_pin` |
| `alias_missing` | ਇੰਸਟਾਲ ਕੀਤਾ foundry-local-sdk ਬਿਲਕੁਲ ਪਿੰਨ ਕੀਤੀ ਰਿਲੀਜ਼ ਨਹੀਂ ਹੈ। | ਰੱਦ ਕੀਤਾ | `FoundryLocalRuleTests.test_alias_missing` |
| `source_not_public` | ਅਲਿਆਸ ਕੈਟਾਲਾਗ ਵਿੱਚ ਨਹੀਂ ਹੈ। ਇਸ ਦੀ ਥਾਂ ਕੋਈ ਹੋਰ ਮਾਡਲ ਨਹੀਂ ਵਰਤਿਆ ਜਾਂਦਾ। | ਰੱਦ ਕੀਤਾ | `FoundryLocalRuleTests.test_source_not_public` |
| `license_not_allowed` | ਅਲਿਆਸ ਰਿਕਾਰਡ ਜਾਂ ਇਸ ਦਾ CPU ਰੂਪ Public ਸਰੋਤ ਤੋਂ ਨਹੀਂ ਹੈ। | ਰੱਦ ਕੀਤਾ | `FoundryLocalRuleTests.test_license_not_allowed` |
| `no_cpu_variant` | ਲਾਇਸੈਂਸ ਗੁੰਮ ਹੈ ਜਾਂ apache-2.0 ਜਾਂ MIT ਨਹੀਂ ਹੈ। | ਰੱਦ ਕੀਤਾ | `FoundryLocalRuleTests.test_no_cpu_variant` |
| `download_size_unknown` | ਅਲਿਆਸ ਦਾ ਕੋਈ CPU ਰੂਪ ਨਹੀਂ ਹੈ। | ਰੱਦ ਕੀਤਾ | `FoundryLocalRuleTests.test_download_size_unknown` |
| `tool_flag_false` | ਰੱਦ ਕੀਤਾ ਗਿਆ | ਏਜੰਟ ਪਾਠ ਲਈ ਟੂਲ ਕਾਲਿੰਗ ਲਾਜ਼ਮੀ ਹੈ ਅਤੇ ਕੈਟਾਲੌਗ ਫਲੈਗ false ਹੈ। | `FoundryLocalRuleTests.test_tool_flag_false` |
| `tool_flag_not_reported` | ਰੱਦ ਕੀਤਾ ਗਿਆ | ਏਜੰਟ ਪਾਠ ਲਈ ਟੂਲ ਕਾਲਿੰਗ ਲਾਜ਼ਮੀ ਹੈ ਅਤੇ ਕੈਟਾਲੌਗ ਵਿੱਚ ਕੋਈ ਫਲੈਗ ਨਹੀਂ ਹੈ। | `FoundryLocalRuleTests.test_tool_flag_not_reported` |
| `probe_failed` | ਰੱਦ ਕੀਤਾ ਗਿਆ | ਜਾਂਚ ਚਲਾਈ ਗਈ ਅਤੇ ਮਾਡਲ ਇਸ ਵਿੱਚ ਪਾਸ ਨਹੀਂ ਹੋਇਆ, ਫਲੈਗ ਜੋ ਵੀ ਕਹਿੰਦਾ ਹੋਵੇ। | `FoundryLocalRuleTests.test_probe_failed` |

### Foundry Local: ਨਹੀਂ ਚਲਾਇਆ ਗਿਆ

| ਕਾਰਨ | ਕਿਸਮ | ਇਸਦਾ ਕੀ ਮਤਲਬ ਹੈ | ਟੈਸਟ |
|---|---|---|---|
| `sdk_not_installed` | ਨਹੀਂ ਚਲਾਇਆ ਗਿਆ | foundry-local-sdk ਇੰਸਟਾਲ ਨਹੀਂ ਹੈ, ਇਸ ਲਈ ਇੱਥੇ Foundry Local ਮੌਜੂਦ ਨਹੀਂ ਹੈ। | `FoundryLocalNotExecutedTests.test_sdk_not_installed` |
| `no_catalog_data` | ਨਹੀਂ ਚਲਾਇਆ ਗਿਆ | ਕੈਟਾਲੌਗ ਡਾਟਾ ਨਹੀਂ ਦਿੱਤਾ ਗਿਆ। ਦੋਵੇਂ ਕੈਟਾਲੌਗ ਫਾਈਲਾਂ ਦਿਓ ਜਾਂ --live ਵਰਤੋ। | `FoundryLocalNotExecutedTests.test_no_catalog_data` |
| `catalog_unreadable` | ਨਹੀਂ ਚਲਾਇਆ ਗਿਆ | ਕੈਟਾਲੌਗ ਫਾਈਲ ਗੁੰਮ ਹੈ, UTF-8 JSON ਨਹੀਂ ਹੈ ਜਾਂ ਇਸਦੀ ਬਣਤਰ ਗਲਤ ਹੈ। | `FoundryLocalNotExecutedTests.test_catalog_unreadable` |
| `probe_not_run` | ਨਹੀਂ ਚਲਾਇਆ ਗਿਆ | ਲਾਈਵ ਜਾਂਚ ਦੀ ਬੇਨਤੀ ਨਹੀਂ ਕੀਤੀ ਗਈ। --live ਉਸ ਵੈਰੀਐਂਟ ਨਾਲ ਦਿਓ ਜੋ ਕੈਸ਼ ਵਿੱਚ ਹੈ। | `FoundryLocalNotExecutedTests.test_probe_not_run` |
| `probe_skipped` | ਨਹੀਂ ਚਲਾਇਆ ਗਿਆ | ਵੈਰੀਐਂਟ ਸਥਾਨਕ ਮਾਡਲ ਕੈਸ਼ ਵਿੱਚ ਨਹੀਂ ਹੈ; ਇਹ ਪ੍ਰੀਫਲਾਈਟ ਕਦੇ ਵੀ ਡਾਊਨਲੋਡ ਨਹੀਂ ਕਰਦੀ। | `FoundryLocalNotExecutedTests.test_probe_skipped` |
| `live_unavailable` | ਨਹੀਂ ਚਲਾਇਆ ਗਿਆ | ਲਾਈਵ ਰਨਟਾਈਮ ਨਹੀਂ ਖੋਲ੍ਹਿਆ ਜਾ ਸਕਿਆ। | `FoundryLocalNotExecutedTests.test_live_unavailable` |

### Foundry Local: ਚੇਤਾਵਨੀਆਂ

| ਚੇਤਾਵਨੀ | ਕਿਸਮ | ਇਸਦਾ ਕੀ ਮਤਲਬ ਹੈ | ਟੈਸਟ |
|---|---|---|---|
| `older_family` | ਚੇਤਾਵਨੀ | phi-3 ਪਰਿਵਾਰ ਪੁਰਾਣਾ ਹੈ; ਨਵੇਂ ਨਮੂਨਿਆਂ ਲਈ ਨਵਾਂ ਪਰਿਵਾਰ ਚੁਣਨਾ ਚਾਹੀਦਾ ਹੈ। | `FoundryLocalWarningTests.test_older_family` |
| `live_cleanup_failed` | ਚੇਤਾਵਨੀ | ਜਾਂਚ ਮੁਕੰਮਲ ਹੋ ਗਈ, ਪਰ SDK ਬੰਦ ਕਰਨ ਵਿੱਚ ਅਸਫਲਤਾ ਹੋਈ। | `FoundryLocalWarningTests.test_live_cleanup_failed` |

## ਹੋਰ ਕੇਸ ਅਤੇ ਉਨ੍ਹਾਂ ਦੇ ਟੈਸਟ

| ਕੇਸ | ਟੈਸਟ |
|---|---|
| ਦੋਵੇਂ ਮੀਲਪੱਥਰ ਬਾਅਦ ਦੀਆਂ ਮਿਤੀਆਂ ਵਾਲਾ, ਸਬੂਤ-ਸਹਿਤ ਯੋਗ ਟਿਊਪਲ ਸਵੀਕਾਰਿਆ ਜਾਂਦਾ ਹੈ | `LifecycleFixtureTests.test_the_eligible_inventory_is_accepted` |
| ਕਟਆਫ਼ ਵਾਲੇ ਦਿਨ ਦਾ ਮੀਲਪੱਥਰ ਰੱਦ ਕੀਤਾ ਜਾਂਦਾ ਹੈ | `LifecycleBoundaryTests.test_a_milestone_must_be_strictly_after_the_cutoff` |
| ਕਟਆਫ਼ ਤੋਂ ਇੱਕ ਦਿਨ ਬਾਅਦ ਦੀ ਹੇਠਲੀ ਹੱਦ ਸਵੀਕਾਰ ਕੀਤੀ ਜਾਂਦੀ ਹੈ | `LifecycleBoundaryTests.test_a_lower_bound_one_day_after_the_cutoff_is_accepted` |
| ਵਿੰਡੋ ਦੇ ਅੰਦਰ ਆਉਣ ਵਾਲਾ ਕੋਈ ਵੀ ਮੀਲਪੱਥਰ ਨਮੂਨੇ ਨੂੰ ਰੱਦ ਕਰ ਦਿੰਦਾ ਹੈ | `LifecycleBoundaryTests.test_either_milestone_inside_the_window_rejects_the_sample` |
| ਕਟਆਫ਼ ਮਹੀਨੇ ਦੇ ਆਖ਼ਰੀ ਦਿਨ ਤੱਕ ਸੀਮਿਤ ਰਹਿੰਦਾ ਹੈ | `LifecycleBoundaryTests.test_the_cutoff_clamps_to_the_month_end` |
| `gpt-5.2` ਵਰਜਨ 2025-12-11, ਮਿਆਦ 2027-06-08 ਨੂੰ ਖ਼ਤਮ ਹੋ ਰਹੀ ਹੈ | `LifecycleFixtureTests.test_gpt_5_2_version_2025_12_11_retiring_2027_06_08_is_rejected` |
| `gpt-4o-mini` ਵਰਜਨ 2024-07-18 | `LifecycleFixtureTests.test_gpt_4o_mini_version_2024_07_18_is_rejected` |
| ਅਜਿਹੀ ਬਰਤਰਫ਼ੀ ਜੋ ਸਿਰਫ਼ ਫੁੱਟਨੋਟ ਵਿੱਚ ਦਿਖਾਈ ਦਿੰਦੀ ਹੈ | `LifecycleFixtureTests.test_a_footnoted_deprecation_inside_the_window_is_rejected` |
| ਹਰ ਰੱਦਗੀ ਵਾਲਾ ਫਿਕਸਚਰ ਆਪਣੇ ਹੀ ਨਿਯਮ ਨੂੰ ਸਰਗਰਮ ਕਰਦਾ ਹੈ | `LifecycleFixtureTests.test_each_rejection_fixture_trips_its_rule` |
| ਪਹਿਲਾਂ ਹੀ ਬਰਤਰਫ਼ ਹੋ ਚੁੱਕਾ ਗ੍ਰੇਡਰ ਨਮੂਨੇ ਨੂੰ ਰੱਦ ਕਰਦਾ ਹੈ | `LifecycleFixtureTests.test_the_ineligible_grader_is_a_model_that_is_already_deprecated` |
| ਬਿਨਾਂ ਪ੍ਰਮਾਣੀਕਰਨ ਵਾਲਾ ਐਕਸਪੋਰਟ ਨਹੀਂ ਚਲਾਇਆ ਗਿਆ | `LifecycleNotExecutedTests.test_an_unauthenticated_export_has_no_records_and_is_not_executed` |
| ਹਰ ਲਾਈਫਸਾਈਕਲ ਨਤੀਜੇ ਵਿੱਚ ਨੈੱਟਵਰਕ ਕਾਲਾਂ ਦੀ ਗਿਣਤੀ ਜ਼ੀਰੋ ਦਰਜ ਹੁੰਦੀ ਹੈ | `LifecycleOutputTests.test_every_outcome_reports_zero_network_calls` |
| ਚੈਟ ਪਾਠ ਸਿਰਫ਼ ਪਾਸ ਹੋਈ ਜਾਂਚ ਤੋਂ ਬਾਅਦ ਹੀ ਸਵੀਕਾਰਿਆ ਜਾਂਦਾ ਹੈ | `FoundryLocalDecisionTests.test_a_chat_lesson_is_accepted_only_after_a_passing_probe` |
| ਏਜੰਟ ਪਾਠ ਸਿਰਫ਼ ਪਾਸ ਹੋਏ ਟੂਲ ਰਾਊਂਡ ਟ੍ਰਿਪ ਤੋਂ ਬਾਅਦ ਹੀ ਸਵੀਕਾਰਿਆ ਜਾਂਦਾ ਹੈ | `FoundryLocalDecisionTests.test_an_agent_lesson_is_accepted_only_after_a_passing_tool_round_trip` |
| Foundry Local ਤੋਂ ਬਿਨਾਂ ਮਸ਼ੀਨ ਉੱਤੇ ਇਹ ਨਹੀਂ ਚਲਾਇਆ ਜਾਂਦਾ ਅਤੇ ਕੁਝ ਵੀ ਨਹੀਂ ਖੋਲ੍ਹਿਆ ਜਾਂਦਾ | `FoundryLocalCommandLineTests.test_a_machine_without_foundry_local_is_not_executed_and_nothing_is_opened` |
| ਲਾਈਵ ਰਨ ਕੈਸ਼ ਵਿੱਚ ਨਾ ਹੋਣ ਵਾਲੇ ਵੈਰੀਐਂਟ ਨੂੰ ਅਣਛੇੜਿਆ ਛੱਡਦਾ ਹੈ | `FoundryLocalCommandLineTests.test_a_live_run_leaves_an_uncached_variant_alone` |

## ਫਿਕਸਚਰ

ਸਾਰੇ ਫਿਕਸਚਰ ਇੱਕ `description`ਨਾਲ ਆਫ਼ਲਾਈਨ JSON ਹਨ। ਕਿਸੇ ਵਿੱਚ ਵੀ ਟੈਨੈਂਟ,
ਸਬਸਕ੍ਰਿਪਸ਼ਨ, ਡਿਪਲੌਇਮੈਂਟ ਦਾ ਨਾਮ, ਕੁੰਜੀ ਜਾਂ ਐਂਡਪੌਇੰਟ ਨਹੀਂ ਹੈ।

| ਫਿਕਸਚਰ | ਸਮੱਗਰੀ |
|---|---|
| `lifecycle/records.json` | ਲਾਈਫਸਾਈਕਲ ਰਿਕਾਰਡ। `gpt-5.2`, `gpt-4o-mini` ਅਤੇ `mistral-document-ai-2512` ਰਿਕਾਰਡਾਂ ਵਿੱਚ ਖੇਤਰੀ ਮਾਡਲ ਸੂਚੀ ਅਤੇ 2026-12-11 ਦੀ ਰਿਟਾਇਰਮੈਂਟ ਸੂਚੀ ਤੋਂ ਪੜ੍ਹੇ ਮੁੱਲ ਹਨ (ਇਹ `gpt-5.2` ਬਰਤਰਫ਼ੀ ਦੀ ਹੇਠਲੀ ਹੱਦ ਹੈ)। ਹਰ `example-*` ਰਿਕਾਰਡ ਕਾਲਪਨਿਕ ਹੈ। |
| `lifecycle/records_unauthenticated.json` | ਸਾਈਨ ਇਨ ਕੀਤੇ ਬਿਨਾਂ ਐਕਸਪੋਰਟ ਕਰਨ ਦੀ ਕੋਸ਼ਿਸ਼। |
| `lifecycle/inventory_eligible.json` | 2026-12-11 ਨੂੰ ਸਵੀਕਾਰ ਕੀਤੇ ਗਏ ਕਾਲਪਨਿਕ ਨਮੂਨੇ। |
| `lifecycle/inventory_regression.json` | ਤਿੰਨ ਰਿਗ੍ਰੈਸ਼ਨ ਨਮੂਨੇ, ਸਾਰੇ 2026-12-11 ਨੂੰ ਰੱਦ ਕੀਤੇ ਗਏ। |
| `lifecycle/inventory_rejections.json` | ਕਾਲਪਨਿਕ ਨਮੂਨੇ, ਜਿਨ੍ਹਾਂ ਵਿੱਚੋਂ ਹਰ ਇੱਕ ਇੱਕ ਨਿਯਮ ਨੂੰ ਸਰਗਰਮ ਕਰਦਾ ਹੈ। |
| `lifecycle/inventory_empty.json` | ਕੋਈ ਨਮੂਨੇ ਨਹੀਂ: ਨਹੀਂ ਚਲਾਇਆ ਗਿਆ। |
| `foundry_local/aliases.json` | ਦੀ ਬਣਤਰ `foundry model list -o json`: ਅਸਲ ਐਕਸਪੋਰਟ ਤੋਂ ਨਕਲ ਕੀਤੇ ਨੌਂ ਰਿਕਾਰਡ ਅਤੇ ਤਿੰਨ ਕਾਲਪਨਿਕ `example-*` ਸਰੋਤ, ਲਾਇਸੈਂਸ ਅਤੇ ਆਕਾਰ ਦੇ ਨਿਯਮਾਂ ਲਈ ਰਿਕਾਰਡ। |
| `foundry_local/variants.json` | ਦੀ ਬਣਤਰ `foundry model list --variants -o json`, ਅਸਲ ਅਤੇ ਕਾਲਪਨਿਕ ਰਿਕਾਰਡਾਂ ਦੇ ਉਸੇ ਅਨੁਪਾਤ ਨਾਲ। |
| `foundry_local/environments.json` | Python ਅਤੇ SDK ਦੇ ਨਾਮਿਤ ਸੰਯੋਜਨ, ਜਿਨ੍ਹਾਂ ਵਿੱਚ Python 3.15 ਅਤੇ 2.5.0 ਅਤੇ 1.2.4 SDK ਸ਼ਾਮਲ ਹਨ। ਇਹ ਵੇਰਵੇ ਹਨ, ਅਸਲ ਇੰਟਰਪ੍ਰੀਟਰ ਨਹੀਂ। |
| `foundry_local/probe_results.json` | ਟੈਸਟ ਡਬਲ ਵਜੋਂ ਵਰਤੇ ਗਏ ਜਾਂਚ ਨਤੀਜੇ। ਦੋ ਅਸਫਲਤਾਵਾਂ SDK 2.5.0 ਤੋਂ ਦਰਜ ਹਨ; ਪਾਸ ਹੋਣ ਅਤੇ ਕੈਸ਼ ਵਿੱਚ ਨਾ ਹੋਣ ਵਾਲੀਆਂ ਬਣਤਰਾਂ ਤਿਆਰ ਕੀਤੀਆਂ ਗਈਆਂ ਹਨ। |

ਸੂਚੀਆਂ ਵਿੱਚ ਦਿੱਤੇ ਰਸਤੇ ਸਿਰਫ਼ ਪਲੇਸਹੋਲਡਰ ਹਨ, ਇਸ ਰਿਪੋਜ਼ਟਰੀ ਦੀਆਂ ਫਾਈਲਾਂ ਨਹੀਂ।
ਅਸਲ ਰਿਕਾਰਡਾਂ ਦੀਆਂ ਮਿਤੀਆਂ 2026-12-11 ਨੂੰ ਪੜ੍ਹੀਆਂ ਗਈਆਂ ਸਨ ਅਤੇ ਹੁਣ ਪੁਰਾਣੀਆਂ ਹੋ ਜਾਣਗੀਆਂ:
ਨਵੇਂ ਫ਼ੈਸਲੇ ਲਈ ਉਨ੍ਹਾਂ ਉੱਤੇ ਭਰੋਸਾ ਕਰਨ ਤੋਂ ਪਹਿਲਾਂ ਸਰੋਤਾਂ ਤੋਂ ਉਨ੍ਹਾਂ ਨੂੰ ਤਾਜ਼ਾ ਕਰੋ।

## ਕੀ ਤਸਦੀਕ ਨਹੀਂ ਕੀਤਾ ਗਿਆ

- ਅਸਲ SDK ਦੇ ਖ਼ਿਲਾਫ਼ Foundry Local ਦੀ ਲਾਈਵ ਜਾਂਚ ਨਹੀਂ ਚਲਾਈ ਗਈ। ਟੈਸਟ
  ਇਸਨੂੰ ਸਿਰਫ਼ ਨਕਲੀ SDK ਰਾਹੀਂ ਚਲਾਉਂਦੇ ਹਨ (`tests/_fake_sdk.py`).
- ਇਹ ਤਸਦੀਕ ਨਹੀਂ ਕੀਤਾ ਗਿਆ ਕਿ SDK ਸ਼ੁਰੂ ਕਰਨ ਜਾਂ ਇਸਦਾ ਕੈਟਾਲੌਗ ਸੂਚੀਬੱਧ ਕਰਨ ਨਾਲ
  ਨੈੱਟਵਰਕ ਬੇਨਤੀਆਂ ਹੁੰਦੀਆਂ ਹਨ ਜਾਂ ਨਹੀਂ। ਮੰਨ ਕੇ ਚੱਲੋ ਕਿ `--live` ਨੈੱਟਵਰਕ ਵਰਤ ਸਕਦਾ ਹੈ।
- SDK ਕੈਟਾਲੌਗ ਦਾ `Public` ਸਰੋਤ ਨਾਲ ਨਕਸ਼ਾ ਕਿਵੇਂ ਬਣਦਾ ਹੈ, ਇਹ ਤਸਦੀਕ ਨਹੀਂ ਕੀਤਾ ਗਿਆ। ਇੱਕ
  ਦਰਜ ਰਨ ਵਿੱਚ SDK ਨੇ 52 ਅਲਿਆਸ ਸੂਚੀਬੱਧ ਕੀਤੇ, ਜਦਕਿ CLI ਨੇ 53, ਬਿਨਾਂ
  `deepseek-r1-1.5b`। ਲਾਈਵ ਕੈਟਾਲੌਗ ਉਸ ਅਲਿਆਸ ਨੂੰ `alias_missing` ਅਤੇ ਇੱਕ
  CLI ਐਕਸਪੋਰਟ ਉਸਨੂੰ `no_cpu_variant`ਵਜੋਂ ਦਰਜ ਕਰਦਾ ਹੈ। ਦੋਵੇਂ ਰੱਦ ਕਰਦੇ ਹਨ।
- ਦੇ ਆਉਟਪੁੱਟ ਦੀਆਂ ਬਣਤਰਾਂ `az cognitiveservices model list` ਅਤੇ ਡਿਪਲੌਇਮੈਂਟਾਂ
  ਸੂਚੀਬੱਧ ਕਰਨ ਵਾਲੀ ਕਮਾਂਡ ਦੀਆਂ ਬਣਤਰਾਂ ਤਸਦੀਕ ਨਹੀਂ ਕੀਤੀਆਂ ਗਈਆਂ।
- ਦਰਜ ਅਸਫਲਤਾਵਾਂ SDK 2.5.0 ਨਾਲ ਹਨ, ਪਿੰਨ ਕੀਤੇ 2.4.1 ਨਾਲ ਨਹੀਂ।
  `lookup_course_topic` ਜਾਂਚ 2.4.1 ਉੱਤੇ ਨਹੀਂ ਚਲਾਈ ਗਈ।
- ਮੰਨਿਆ ਗਿਆ ਹੈ ਕਿ ਹਰ ਅਲਿਆਸ ਲਈ ਇੱਕ CPU ਵੈਰੀਐਂਟ ਹੈ: ਸੂਚੀ ਵਿੱਚ ਪਹਿਲਾ।
- ਬਿਨਾਂ ਟਾਈਮਜ਼ੋਨ ਆਫ਼ਸੈੱਟ ਵਾਲੀ ਮਿਤੀ ਅਤੇ ਸਮੇਂ ਨੂੰ UTC ਮੰਨਿਆ ਜਾਂਦਾ ਹੈ।
- ਗਾਰਡ ਟੈਸਟ ਚੇਤਾਵਨੀ-ਸੂਚਕ ਹਨ, ਸਬੂਤ ਨਹੀਂ। ਉਹ ਇੰਪੋਰਟਾਂ ਅਤੇ ਨਾਮਾਂ ਦੀ ਜਾਂਚ ਕਰਦੇ ਹਨ ਅਤੇ
  ਇਹ ਨਹੀਂ ਦਿਖਾ ਸਕਦੇ ਕਿ ਕੋਡ ਦਾ ਕੋਈ ਰਸਤਾ ਨੈੱਟਵਰਕ ਤੱਕ ਨਹੀਂ ਪਹੁੰਚਦਾ।
- ਟੈਸਟ ਸਿਰਫ਼ Windows ਉੱਤੇ, Python 3.10 ਤੋਂ 3.15.2 ਤੱਕ ਚਲਾਏ ਗਏ। Python 3.15
  ਵਿੱਚ Foundry Local ਪ੍ਰੀਫਲਾਈਟ ਕੇਸ ਦੀ ਜਾਂਚ ਵਰਣਿਤ ਵਾਤਾਵਰਣ ਨਾਲ ਕੀਤੀ ਗਈ ਹੈ,
  ਅਸਲ 3.15 ਇੰਟਰਪ੍ਰੀਟਰ ਉੱਤੇ SDK ਨਾਲ ਨਹੀਂ, ਕਿਉਂਕਿ ਪਿੰਨ ਕੀਤਾ SDK
  3.15 ਦਾ ਸਮਰਥਨ ਨਹੀਂ ਕਰਦਾ।

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**ਅਸਵੀਕਾਰੋਪਣ**:
ਇਸ ਦਸਤਾਵੇਜ਼ ਦਾ ਅਨੁਵਾਦ ਏਆਈ ਅਨੁਵਾਦ ਸੇਵਾ [Co-op Translator](https://github.com/Azure/co-op-translator) ਦੀ ਵਰਤੋਂ ਕਰਕੇ ਕੀਤਾ ਗਿਆ ਹੈ। ਜਦੋਂ ਕਿ ਅਸੀਂ ਸਹੀਤਾਵਾਂ ਲਈ ਯਤਨਸ਼ੀਲ ਹਾਂ, ਕਿਰਪਾ ਕਰਕੇ ਧਿਆਨ ਰੱਖੋ ਕਿ ਸਵੈਚਾਲਿਤ ਅਨੁਵਾਦਾਂ ਵਿੱਚ ਗਲਤੀਆਂ ਜਾਂ ਅਸਮੱਤਿਆਵਾਂ ਹੋ ਸਕਦੀਆਂ ਹਨ। ਮੂਲ ਦਸਤਾਵੇਜ਼ ਆਪਣੀ ਮੂਲ ਭਾਸ਼ਾ ਵਿੱਚ ਅਧਿਕਾਰਕ ਸਰੋਤ ਮੰਨਿਆ ਜਾਣਾ ਚਾਹੀਦਾ ਹੈ। ਜਰੂਰੀ ਜਾਣਕਾਰੀ ਲਈ, ਪੇਸ਼ੇਵਰ ਮਨੁੱਖੀ ਅਨੁਵਾਦ ਦੀ ਸਿਫ਼ਾਰਸ਼ ਕੀਤੀ ਜਾਂਦੀ ਹੈ। ਅਸੀਂ ਇਸ ਅਨੁਵਾਦ ਦੇ ਉਪਯੋਗ ਤੋਂ ਪੈਦਾ ਹੋਣ ਵਾਲੀਆਂ ਕਿਸੇ ਵੀ ਗਲਤਫਹਿਮੀਆਂ ਜਾਂ ਗਲਤ ਵਿਆਖਿਆਵਾਂ ਲਈ ਜਵਾਬਦੇਹ ਨਹੀਂ ਹਾਂ।
<!-- CO-OP TRANSLATOR DISCLAIMER END -->