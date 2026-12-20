# Opcjonalnie: generowanie i edytowanie obrazów za pomocą modelu obrazowego MAI

> **Status: przetestowano na żywo na jednym modelu, z ograniczeniami.** Dnia 2026-12-11 operacje `generate` i `edit` logowanie za pomocą Microsoft Entra ID, sprawdzanie rozmiarów, budżet na obrazy oraz komunikaty o błędach dotyczące nieprawidłowej nazwy wdrożenia i zbyt wielu żądań (429) przetestowano na prywatnym wdrożeniu testowym jednego modelu obrazowego MAI. Logowanie za pomocą klucza API, błędy filtra treści, przekierowania, obrazy JPEG, edycje wielu obrazów i rozmiary powyżej 1 048 576 pikseli **nie** testowano na żywo (tylko niektóre przetestowano na lokalnym serwerze testowym). Ten model testowy zostanie wycofany 2027-05-01, więc nie spełnia sześciomiesięcznej zasady obowiązującej w tym kursie; to laboratorium nie wskazuje żadnego modelu jako domyślnego ani go nie poleca. Zobacz [Zanim zaczniesz](#before-you-start).

To **opcjonalne** laboratorium hostowane. Pozostałe lekcje dotyczące wizji komputerowej wykonujesz na własnym komputerze. To laboratorium korzysta z modelu działającego w chmurze, więc potrzebujesz konta Azure i wdrożonego modelu, a każda wygenerowana grafika kosztuje.

## Czego się nauczysz

- Jak poprosić model obrazowy o **wygenerowanie** obrazu na podstawie tekstu.
- Jak poprosić go o **edytowanie** przekazanego mu obrazu.
- Jak ograniczyć rozmiar i koszt laboratorium za pomocą wbudowanego budżetu na obrazy.
- Jak odpowiedzialnie korzystać z obrazów generowanych przez AI.

## Co potrafią, a czego nie potrafią modele obrazowe MAI

Modele obrazowe MAI przyjmują **tekst i obrazy, a na wyjściu generują obraz**. Tworzą i edytują obrazy.

Nie **potrafią** patrzeć na obraz i opisywać to, co się na nim znajduje. Zgodnie z informacjami na stronach Microsoft Learn, które sprawdziliśmy 2026-12-11, żaden model MAI nie wykonuje klasyfikacji obrazów, wykrywania obiektów ani segmentacji. Dlatego lekcje dotyczące klasyfikacji, wykrywania i segmentacji w tej sekcji pozostają bez zmian. Celem tych lekcji jest poznanie działania takich modeli.

## Zanim zaczniesz

### Najpierw sprawdź cykl życia modelu

Dostępność modeli szybko się zmienia. Dnia **2026-12-11** znaleźliśmy następujące informacje:

| Rodzina modeli | Informacje w Microsoft Learn |
|---|---|
| MAI-Image-2.5, 2.5-Flash, 2.5-Pro | Wersja zapoznawcza, **wycofane 2026-11-24** |
| MAI-Image-2.6, 2.6-Flash | Na stronie [harmonogramu wycofywania](https://learn.microsoft.com/azure/foundry/openai/concepts/model-retirement-schedule) wymienione jako ogólnie dostępne, z datą wycofania **2027-05-01**. Na stronie [modeli](https://learn.microsoft.com/azure/foundry/foundry-models/concepts/models-sold-directly-by-azure) oznaczono je jako wersje zapoznawcze. Informacje w Learn są tu sprzeczne. |
| MAI-Image-2.7, 2.7-Flash | Wersje zapoznawcze. Nie ma ich jeszcze w harmonogramie wycofywania. |

Zatem **w chwili pisania tej lekcji żaden model obrazowy MAI nie był jednocześnie ogólnie dostępny i dostatecznie odległy od daty wycofania** gdy pisano tę lekcję. Otwórz harmonogram wycofywania, wybierz model, który jest nadal dostępny, i użyj nazwy jego wdrożenia w miejscu, w którym ta lekcja podaje `<your-deployment-name>`. Harmonogram jest źródłem prawdziwych informacji, a nie ta tabela.

### Koszt

Każdy obraz kosztuje. Nie udało nam się odczytać aktualnej ceny, ponieważ (strona cennika Azure ładuje ceny za pomocą skryptów). Przed rozpoczęciem sprawdź [stronę cennika Azure](https://azure.microsoft.com/pricing/) . W przykładzie Microsoftu podano cenę $0.05 za obraz w przypadku MAI-Image-2.5, który został wycofany, więc nie polegaj na tej cenie.

Notatnik wykorzystuje **5 obrazów** i zatrzymuje się przy **10**. Zmień budżet tylko wtedy, gdy rozumiesz związane z tym koszty.

### Limity szybkości

Nowe konta mogą mieć niskie limity. Według Learn limit poziomu 1 wynosi 6 żądań na minutę dla modeli 2.6 i 2 na minutę dla modeli 2.5, a limit poziomu 0 (— bezpłatnego —) wynosi 0. Jeśli pojawi się błąd „zbyt wiele żądań” (HTTP 429, kod `RateLimitReached`), zaczekaj przez czas podany przez usługę w `retry-after-ms` nagłówku (komunikat pokazuje go w sekundach) i spróbuj ponownie. Wdrożenie o bardzo małej pojemności często zwraca ten błąd, nawet przy kolejnych pojedynczych żądaniach. Kod celowo nie ponawia żądań automatycznie, żeby nie naliczyć opłat za ponowienie, o którym nie wiesz. Błąd 429 nie wygenerował obrazu, więc nie pomniejsza budżetu na obrazy.

Podczas testu na żywo zaobserwowano też dwie inne rzeczy: nieprawidłowa nazwa wdrożenia powoduje błąd HTTP 404 z kodem `DeploymentNotFound`, a edycja zwraca plik PNG, którego rozmiar nie zawsze jest taki sam jak rozmiar obrazu wejściowego (obraz wejściowy 768 x 768 miał po przetworzeniu rozmiar 1024 x 1024), dlatego odczytaj rozmiar wyniku, zamiast go zakładać.

### Czego potrzebujesz

- Subskrypcji Azure i zasobu Microsoft Foundry.
- Wdrożonego modelu obrazowego MAI. Wdrożenie wymaga roli takiej jak Cognitive Services Contributor.
- Uprawnień do wywoływania modelu. Nie udało nam się ustalić, jakiej roli w płaszczyźnie danych wymaga Entra ID, dlatego zapytaj właściciela zasobu.
- Python 3 (testy offline przeprowadzono w wersji 3.13).

## Konfiguracja

```bash
cd lessons/4-ComputerVision/X1-MAIVision
pip install -r requirements.txt
```

Ustaw te zmienne środowiskowe. Notatnik odczytuje je i nigdy ich nie wyświetla.

| Zmienna | Znaczenie |
|---|---|
| `MAI_ENDPOINT` | Adres zasobu, na przykład `https://<resource>.services.ai.azure.com` (bez ścieżki na końcu) |
| `MAI_IMAGE_DEPLOYMENT` | Nazwa nadana wdrożeniu. Nie ma wartości domyślnej. |
| `MAI_API_KEY` | Opcjonalnie. Jeśli nie jest ustawiona, kod loguje się za pomocą Microsoft Entra ID. |

**Preferuj Entra ID.** Korzysta ono z Twojego własnego logowania (na przykład po `az login`) i nie trzeba ujawniać żadnego sekretu. Klucza używaj tylko wtedy, gdy musisz; przechowuj go w zmiennej środowiskowej i nigdy nie wklejaj do notatnika ani nie zatwierdzaj w repozytorium.

## Uruchom laboratorium

Otwórz [MAIImageFoundry.ipynb](MAIImageFoundry.ipynb) i uruchamiaj komórki po kolei. Notatnik:

1. Nawiąże połączenie i sprawdzi ustawienia przed wysłaniem czegokolwiek.
2. Wygeneruje obraz kubka.
3. Edytuje ten obraz.
4. Narysuje przybliżony szkic za pomocą Pillow i przekształci go w obraz.
5. Porówna nieprecyzyjny monit z konkretnym.
6. Pokaże, jaka część budżetu pozostała.

[mai_image_client.py](../../../../../lessons/4-ComputerVision/X1-MAIVision/mai_image_client.py) to niewielki klient, którego kod możesz przeczytać. Sprawdza rozmiary obrazów **przed** wysłaniem: każdy bok musi mieć co najmniej 768 pikseli, a łączna liczba pikseli nie może domyślnie przekraczać 1 048 576 (czyli najostrzejszego udokumentowanego limitu, dzięki czemu działa wszędzie). Niektóre modele dopuszczają więcej; na karcie modelu MAI Image 2.7 podano 4 194 304. Możesz przekazać większe wartości `Limits` jeśli Twój model na to pozwala.

Aby uruchomić testy offline (nie potrzebujesz Azure):

```bash
python -m unittest discover -s tests -v
```

## Odpowiedzialne korzystanie z obrazów

Modele obrazowe mogą nadal generować szkodliwe lub niesprawiedliwe obrazy, nawet przy włączonych filtrach bezpieczeństwa Microsoftu. W Learn jako obszary ryzyka wymieniono przemoc, treści seksualne, osoby publiczne i znaki towarowe.

- **Nie** generuj ani nie edytuj obrazów przedstawiających prawdziwe osoby bez ich zgody ani w celu naśladowania kogoś.
- **Nie** edytuj zdjęć dzieci. Fotorealistyczne edycje wizerunków osób małoletnich są domyślnie blokowane.
- **Nie** używaj poufnych danych osobowych w promptach ani na obrazach wejściowych.
- Wizerunki generowanych osób mogą odzwierciedlać uprzedzenia obecne w danych treningowych. Oceniaj cały zbiór, a nie pojedynczy obraz.
- **Informuj, że obraz został wygenerowany przez AI** gdy go udostępniasz. W przeczytanym przez nas artykule nie znaleźliśmy informacji o wbudowanych metadanych dotyczących pochodzenia ani znaku wodnym, więc nie zakładaj, że sam plik to sygnalizuje.

Jeśli filtr zablokuje żądanie, kod zgłasza wyjątek `MAIContentFilterError`. Rzeczywisty format błędu nie jest udokumentowany, więc kod wykrywa go na podstawie komunikatu. To tylko przypuszczenie.

## Dalsza lektura

- [Wdrażanie modeli obrazowych MAI i korzystanie z nich w Microsoft Foundry](https://learn.microsoft.com/azure/foundry/foundry-models/how-to/use-foundry-models-mai-image)
- [Harmonogram wycofywania modeli](https://learn.microsoft.com/azure/foundry/openai/concepts/model-retirement-schedule)
- [Przykłady Microsoft AI](https://github.com/microsoft-foundry/microsoft-ai-samples) (poszukaj `mai-image` folderów)
- Powiązane lekcje: [GAN-y](../10-GANs/README.md) i [Sieci multimodalne](../../X-Extras/X1-MultiModal/README.md)

## Zadanie

Wykonaj [zadanie](assignment.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Zastrzeżenie**:
Niniejszy dokument został przetłumaczony za pomocą usługi tłumaczenia AI [Co-op Translator](https://github.com/Azure/co-op-translator). Choć dążymy do dokładności, prosimy pamiętać, że automatyczne tłumaczenia mogą zawierać błędy lub niedokładności. Oryginalny dokument w jego języku źródłowym należy uznawać za autorytatywne źródło. W przypadku informacji krytycznych zalecane jest skorzystanie z profesjonalnego tłumaczenia wykonanego przez człowieka. Nie ponosimy odpowiedzialności za jakiekolwiek nieporozumienia lub błędne interpretacje wynikające z użycia tego tłumaczenia.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->