# ಮಾದರಿ ಪೂರ್ವಪರಿಶೀಲನೆಗಳು

ಪಾಠದಲ್ಲಿ ಮಾದರಿಯನ್ನು ಬಳಸಬಹುದೆಂದು ದಿನಾಂಕವಿರುವ ಸಾಕ್ಷ್ಯದೊಂದಿಗೆ ಕೊಡುಗೆದಾರರು ತೋರಿಸಲು ನೆರವಾಗುವ ಎರಡು ಸಣ್ಣ ಪರಿಶೀಲನೆಗಳು.
ಮಾದರಿಯನ್ನು ಅವಲಂಬಿಸಿರುವ ಮಾದರಿ ವಿಷಯವನ್ನು ವಿಲೀನಗೊಳಿಸುವ ಅಥವಾ ಪ್ರಕಟಿಸುವ ಮೊದಲು ಒಂದನ್ನು ಚಲಾಯಿಸಿ,
ಅದರ ಫಲಿತಾಂಶವನ್ನು ಪುಲ್ ರಿಕ್ವೆಸ್ಟ್‌ನೊಂದಿಗೆ ಉಳಿಸಿಕೊಳ್ಳಿ.

| ಉಪಕರಣ | ಇದು ಯಾವ ಪ್ರಶ್ನೆಗೆ ಉತ್ತರಿಸುತ್ತದೆ | ಫೈಲ್ |
|---|---|---|
| ಜೀವನಚಕ್ರ ಪೂರ್ವಪರಿಶೀಲನೆ | ಈ ನಿಖರ ಆವೃತ್ತಿ, ಪ್ರದೇಶ ಮತ್ತು ನಿಯೋಜನೆ ಪ್ರಕಾರದ ಕ್ಲೌಡ್ ಮಾದರಿಯನ್ನು ಪರಿಶೀಲನೆಯ ದಿನಾಂಕದಿಂದ ಆರು ಕ್ಯಾಲೆಂಡರ್ ತಿಂಗಳ ನಂತರವೂ ಒದಗಿಸಲಾಗುತ್ತಿದೆಯೇ? | `lifecycle_preflight.py` |
| Foundry Local ಪೂರ್ವಪರಿಶೀಲನೆ | ಪಿನ್ ಮಾಡಿದ SDK ಇರುವ ಯಂತ್ರದಲ್ಲಿ ಪಾಠಕ್ಕೆ ಈ Foundry Local ಅಲಿಯಾಸ್ ಅನ್ನು ಬಳಸಬಹುದೇ? | `foundry_local_preflight.py` |

ಎರಡೂ ಉಪಕರಣಗಳು Python ಪ್ರಮಾಣಿತ ಲೈಬ್ರರಿಯನ್ನು ಮಾತ್ರ ಬಳಸುತ್ತವೆ. ಪ್ರತಿಯೊಂದೂ ಸರಳ
ಕಾರ್ಯಗಳ ಸಮೂಹವಾಗಿದ್ದು, ಉಲ್ಲೇಖ ದಿನಾಂಕ ಮತ್ತು ಡೇಟಾವನ್ನು ತೆಗೆದುಕೊಂಡು ಕಾರಣಗಳೊಂದಿಗೆ
ನಿರ್ಧಾರವನ್ನು ನೀಡುತ್ತದೆ; ಜೊತೆಗೆ ಸರಳ ಕಮಾಂಡ್ ಲೈನ್ ಇರುತ್ತದೆ. ಜೀವನಚಕ್ರ ಪೂರ್ವಪರಿಶೀಲನೆಯು ನೀವು ಒದಗಿಸಿದ ಎರಡು JSON ಫೈಲ್‌ಗಳನ್ನು ಓದುತ್ತದೆ
ಮತ್ತು ಯಾವುದೇ ನೆಟ್‌ವರ್ಕ್ ಕರೆ ಮಾಡುವುದಿಲ್ಲ. Foundry Local ಪೂರ್ವಪರಿಶೀಲನೆಯು
ಉಳಿಸಿದ ಕ್ಯಾಟಲಾಗ್ ಫೈಲ್‌ಗಳನ್ನು ಓದುತ್ತದೆ; ಐಚ್ಛಿಕ `--live` ಪ್ರೋಬ್ ಮಾತ್ರ ಸ್ಥಾಪಿಸಲಾದ SDK ಅನ್ನು ಬಳಸುತ್ತದೆ.
ಯಾವುದೇ ಉಪಕರಣವು ಮಾದರಿಯನ್ನು ಡೌನ್‌ಲೋಡ್ ಮಾಡುವುದಿಲ್ಲ ಅಥವಾ Foundry Local ಸೇವೆಯನ್ನು ಪ್ರಾರಂಭಿಸುವುದಿಲ್ಲ.

| ನಿರ್ಗಮನ ಕೋಡ್ | ನಿರ್ಧಾರ | ಅರ್ಥ |
|---|---|---|
| 0 | ಸ್ವೀಕರಿಸಲಾಗಿದೆ | ಪ್ರತಿಯೊಂದು ಅಂಶವೂ ಪ್ರತಿಯೊಂದು ನಿಯಮದಲ್ಲಿ ಉತ್ತೀರ್ಣವಾಗಿದೆ. |
| 1 | ತಿರಸ್ಕರಿಸಲಾಗಿದೆ | ಕನಿಷ್ಠ ಒಂದು ನಿಯಮವು ಒಂದು ಅಂಶವನ್ನು ತಿರಸ್ಕರಿಸಿದೆ. |
| 2 | ಕಾರ್ಯಗತಗೊಳಿಸಲಾಗಿಲ್ಲ | ಯಾವುದನ್ನೂ ಸಾಬೀತುಪಡಿಸಲಾಗಿಲ್ಲ: ಡೇಟಾ, ಉಪಕರಣ ಅಥವಾ ಸೈನ್-ಇನ್ ಇರಲಿಲ್ಲ. ಇದು ವೈಫಲ್ಯವೂ ಅಲ್ಲ, ಅನುಮೋದನೆಯೂ ಅಲ್ಲ. ಪಾರ್ಸ್ ಮಾಡಲಾಗದ ಕಮಾಂಡ್ ಲೈನ್ ಕೂಡ 2 ಅನ್ನು ನಿರ್ಗಮನ ಕೋಡ್ ಆಗಿ ನೀಡುತ್ತದೆ. |

ಪ್ರತಿಯೊಂದು ಉಪಕರಣವೂ ತನ್ನ JSON ಫಲಿತಾಂಶವನ್ನು stdout ನಲ್ಲಿ ಮತ್ತು ಸಂಕ್ಷಿಪ್ತ ಸಾರಾಂಶವನ್ನು stderr ನಲ್ಲಿ ಮುದ್ರಿಸುತ್ತದೆ. ಇದರಲ್ಲಿ
PowerShell ನಲ್ಲಿ ನಿರ್ಗಮನ ಕೋಡ್ ಅನ್ನು ಓದಿ `$LASTEXITCODE`. `--output PATH` ಜೊತೆಗೆ
JSON ಅನ್ನು UTF-8 ಫೈಲ್‌ಗೆ ಬರೆಯುತ್ತದೆ.

ಸ್ವೀಕೃತ ಫಲಿತಾಂಶವು ದಿನಾಂಕವಿರುವ ದಾಖಲೆ; ಖಾತರಿಯಲ್ಲ. ಒದಗಿಸುವವರು
ತುರ್ತು ನಿವೃತ್ತಿ ಸೇರಿದಂತೆ ವೇಳಾಪಟ್ಟಿಯನ್ನು ಬದಲಾಯಿಸಬಹುದು. ಪೂರ್ವಪರಿಶೀಲನೆಯನ್ನು ಮತ್ತೆ ಚಲಾಯಿಸಿ
ವಿಲೀನಗೊಳಿಸುವ ಮೊದಲು ಮತ್ತು ಪ್ರಕಟಿಸುವ ಮೊದಲು, ಅದರ ನಂತರ ಮಾಸಿಕವಾಗಿ, ಹಾಗೆಯೇ ಜೀವನಚಕ್ರ ಸೂಚನೆ ಬಂದ ತಕ್ಷಣ.
ಉದ್ದೇಶಪೂರ್ವಕವಾಗಿ “ಸುರಕ್ಷಿತ” ಮಾದರಿಗಳ ಪಟ್ಟಿ ಇಲ್ಲ:
ಸಾಕ್ಷ್ಯವೇ ನಿರ್ಧಾರ. ಪೂರ್ವಪರಿಶೀಲನೆಗಳು ಕ್ಲೌಡ್ ನಿಯೋಜನೆಯ ಅನುಮತಿಗಳು, ಕೋಟಾ,
ಸಂಪರ್ಕಗಳು ಅಥವಾ ಉಪಕರಣ ಬೆಂಬಲವನ್ನು ಪರಿಶೀಲಿಸುವುದಿಲ್ಲ.

## ಪರೀಕ್ಷೆಗಳನ್ನು ಚಲಾಯಿಸಿ

ರೆಪೊಸಿಟರಿಯ ಮೂಲದಿಂದ:

```powershell
python -m unittest discover -s etc/model-preflight/tests -v
```

ಪರೀಕ್ಷೆಗಳಿಗೆ ನೆಟ್‌ವರ್ಕ್, Azure ಚಂದಾದಾರಿಕೆ ಅಥವಾ Foundry Local ಯಾವುದೂ ಬೇಕಾಗಿಲ್ಲ. ಅವು
ಇಲ್ಲಿರುವ ಫೈಲ್‌ಗಳನ್ನು `fixtures/` ಮತ್ತು ಪರೀಕ್ಷಾ ಡಬಲ್‌ಗಳನ್ನು ಬಳಸುತ್ತವೆ; ಪೂರ್ವಪರಿಶೀಲನೆಯು
ನೆಟ್‌ವರ್ಕ್ ಸಂಪರ್ಕ ತೆರೆಯಲು ಪ್ರಯತ್ನಿಸಿದರೆ ವಿಫಲವಾಗುತ್ತವೆ. ಅವು Python 3.10, 3.11, 3.12, 3.13, 3.14 ಮತ್ತು 3.15.2 ನಲ್ಲಿ ಉತ್ತೀರ್ಣವಾಗುತ್ತವೆ
(ಇವುಗಳನ್ನು 2026-12-12 ರಂದು Windows ನಲ್ಲಿ ಮಾತ್ರ ಚಲಾಯಿಸಲಾಗಿದೆ). ಕೆಲವು ಪರೀಕ್ಷೆಗಳು ಪರೀಕ್ಷಾ ಫೈಲ್‌ಗಳ ಪಕ್ಕದಲ್ಲಿ ಅಲ್ಪಾವಧಿಯ `scratch-*`
ಫೋಲ್ಡರ್‌ಗಳನ್ನು ಬರೆಯುತ್ತವೆ ಮತ್ತು ಅವನ್ನು ಅಳಿಸುತ್ತವೆ; ಮಧ್ಯೆ ನಿಂತ ಚಲಾವಣೆಯ ನಂತರ ಉಳಿದಿರುವ ಯಾವುದೇ ಫೋಲ್ಡರ್‌ಗಳನ್ನು
ಅಳಿಸಿ.

## ಜೀವನಚಕ್ರ ಪೂರ್ವಪರಿಶೀಲನೆ

### ಇದು ಏನನ್ನು ನಿರ್ಧರಿಸುತ್ತದೆ

ರವಾನಿಸಲಾದ ಪ್ರತಿಯೊಂದು ಮಾದರಿ ವಿಷಯಕ್ಕೂ, ಪೂರ್ವಪರಿಶೀಲನೆಯು ಮಾದರಿ, ನಿಖರ ಆವೃತ್ತಿ,
ಸ್ಥಳ, ನಿಯೋಜನೆ ಪ್ರಕಾರ ಮತ್ತು ಅಪ್‌ಗ್ರೇಡ್ ನೀತಿಯ ಸಂಯೋಜನೆಯನ್ನು ತೆಗೆದುಕೊಂಡು ಅದನ್ನು ಜೀವನಚಕ್ರದ
ದಾಖಲೆಯೊಂದಿಗೆ ಪರಿಶೀಲಿಸುತ್ತದೆ. ಅಡಗಿದ ಅವಲಂಬನೆಗಳು (ಮೌಲ್ಯಮಾಪಕ, ಉಪಕರಣ ಮಾದರಿ, ಏಜೆಂಟ್ ವ್ಯಾಖ್ಯಾನ ಅಥವಾ
ರೂಟರ್) ಇವುಗಳಿಗೂ ಅದೇ ನಿಯಮಗಳು ಅನ್ವಯಿಸುತ್ತವೆ; ವಿಫಲವಾಗುವ ಅವಲಂಬನೆಯಿದ್ದರೆ ಮಾದರಿ ವಿಷಯ ತಿರಸ್ಕೃತವಾಗುತ್ತದೆ. ಒಂದು
ನಿಯೋಜನೆ ಹೆಸರು ಅಥವಾ ಪರಿಸರ ವೇರಿಯೇಬಲ್ ಮಾದರಿಯ ಗುರುತಲ್ಲ: ಅದು ಯಾವುದಕ್ಕೆ ಪರಿಹಾರವಾಗುತ್ತದೆ ಎಂಬುದನ್ನು
ಬರೆಯಿರಿ.

ಕಡಿತ ದಿನಾಂಕವೆಂದರೆ ಉಲ್ಲೇಖ ದಿನಾಂಕಕ್ಕೆ ಆರು ಕ್ಯಾಲೆಂಡರ್ ತಿಂಗಳುಗಳನ್ನು ಸೇರಿಸಿ, ತಿಂಗಳ ಕೊನೆಯ ದಿನಕ್ಕೆ ಮಿತಿಗೊಳಿಸಿದ ದಿನಾಂಕ:
2026-12-11 ಕ್ಕೆ 2027-06-11 ಬರುತ್ತದೆ ಮತ್ತು 2026-08-31 ಕ್ಕೆ 2027-02-28 ಬರುತ್ತದೆ. ಒಂದು
ಮಾದರಿ ವಿಷಯವನ್ನು ಸ್ವೀಕರಿಸುವುದು ಅದರ ಅಸಮ್ಮತಿ ಮತ್ತು ನಿವೃತ್ತಿ ದಿನಾಂಕಗಳೆರಡೂ
ಕಡಿತ ದಿನಾಂಕಕ್ಕಿಂತ ಕಟ್ಟುನಿಟ್ಟಾಗಿ ನಂತರವಿದ್ದಾಗ ಮಾತ್ರ. ಕಡಿತ ದಿನಾಂಕದ ಮೈಲಿಗಲ್ಲು ತಿರಸ್ಕೃತವಾಗುತ್ತದೆ. ನಿವೃತ್ತಿಯ ನಂತರ,
ಮಾದರಿಗೆ ಮಾಡಿದ ವಿನಂತಿಗಳು ಹಿಂತಿರುಗಿಸುತ್ತವೆ `410 Gone`.

ಉಪಕರಣವು ಸುರಕ್ಷಿತವಾಗಿ ನಿರಾಕರಿಸುತ್ತದೆ. ತಿರಸ್ಕಾರಕ್ಕೆ ಎರಡು ವಿಧಗಳಿವೆ:

| ವಿಧ | ಯಾವಾಗ | ಕೊಡುಗೆದಾರರು ಏನು ಮಾಡಬಹುದು |
|---|---|---|
| ಹೊರಗಿಡಲಾಗಿದೆ | ಮಾದರಿ ಹೊಂದಿಕೆಯಾಗುವುದಿಲ್ಲ ಎಂದು ಸಾಕ್ಷ್ಯ ತೋರಿಸುತ್ತದೆ: ಪೂರ್ವವೀಕ್ಷಣೆ, ಹಳೆಯದು, ಅಸಮ್ಮತಿಗೆ ಒಳಗಾದ, ಅಸಮ್ಮತಿಗೊಂಡ ಅಥವಾ ನಿವೃತ್ತ ಹಂತ; ಕಾಲಾವಧಿಯೊಳಗಿನ ಮೈಲಿಗಲ್ಲು; ಅಥವಾ ಬೇರೆ ಆವೃತ್ತಿಗೆ ಕೊಂಡೊಯ್ಯಬಹುದಾದ ಅಪ್‌ಗ್ರೇಡ್ ನೀತಿ ಅಥವಾ ನಿಯೋಜನೆ. | ಬೇರೆ ಮಾದರಿಯನ್ನು ಆಯ್ಕೆಮಾಡಿ. |
| ಪರಿಶೀಲಿಸಲಾಗಿಲ್ಲ | ಸಾಕ್ಷ್ಯ ಇಲ್ಲ, ಹಳೆಯದು, ಪರಸ್ಪರ ವಿರೋಧಿ ಅಥವಾ ಬೇರೆ ಪ್ರದೇಶ, ನಿಯೋಜನೆ ಪ್ರಕಾರ ಅಥವಾ ಆವೃತ್ತಿಗೆ ಸಂಬಂಧಿಸಿದ್ದು; ಅಥವಾ ದಿನಾಂಕವು ಕಡಿತ ದಿನಾಂಕಕ್ಕಿಂತ ನಂತರವಿಲ್ಲದ ಕೇವಲ ಕೆಳಮಿತಿ. | ಸಾಕ್ಷ್ಯವನ್ನು ಸರಿಪಡಿಸಿ, ಇಲ್ಲವೇ ಸ್ಥಳೀಯ ಅಭ್ಯಾಸವನ್ನಷ್ಟೇ ಒದಗಿಸಿ. |

### ಕೆಳಮಿತಿಗಳು ಮತ್ತು ಹಂತಗಳು

ದಾಖಲೆಯು ದಿನಾಂಕವನ್ನು ಕೆಳಮಿತಿಯಾಗಿ ಗುರುತಿಸಬಹುದು; ಅಂದರೆ “ಇದಕ್ಕಿಂತ ಮುಂಚೆಯಲ್ಲ” ಎಂದರ್ಥ. ಒಂದು ಕೆಳಮಿತಿ
ಕಡಿತ ದಿನಾಂಕಕ್ಕಿಂತ ನಂತರವಿದ್ದರೆ ಉತ್ತೀರ್ಣವಾಗುತ್ತದೆ; ಅದಕ್ಕೆ ಸಮನಾಗಿದ್ದರೆ ಅಥವಾ ಅದಕ್ಕಿಂತ ಮೊದಲು ಇದ್ದರೆ ಪರಿಶೀಲಿಸಲಾಗದಂತಾಗುತ್ತದೆ, ಏಕೆಂದರೆ
ನಿಜವಾದ ದಿನಾಂಕವು ನಂತರದಲ್ಲಿದೆ ಎಂಬುದು ತಿಳಿದಿಲ್ಲ. ಕೆಳಮಿತಿಗಳನ್ನು ದಾಖಲೆಯು
ಎಂದು ಹೇಳಿದಾಗ ಮಾತ್ರ ಅನುಮತಿಸಲಾಗುತ್ತದೆ `cloud` ಎಂಬುದು `public` ಮತ್ತು `fine_tuned` ಎಂಬುದು `false`. ಅಸಾಧಾರಣ ಜೀವನಚಕ್ರವನ್ನು
ಪ್ರಕಾಶಕರು ಅನುಸರಿಸುತ್ತಾರೆಯೇ ಎಂಬುದು ಪರಿಶೀಲಕರ ನಿರ್ಧಾರ;
ಉಪಕರಣದ ನಿರ್ಧಾರವಲ್ಲ.

ನೀತಿ ಲೆಕ್ಕಾಚಾರದಿಂದ ಮಾತ್ರ ಕೆಳಮಿತಿಯನ್ನು ನಿರ್ಧರಿಸಬೇಡಿ. ಪ್ರಕಟಿತ
ನಿವೃತ್ತಿ ದಿನಾಂಕವು `gpt-5.2` ಆವೃತ್ತಿಯ `2025-12-11` 2027-06-08 ಆಗಿದೆ; ಆವೃತ್ತಿಯ ದಿನಾಂಕಕ್ಕೆ 18 ತಿಂಗಳು ಸೇರಿಸಿದ ದಿನಾಂಕಕ್ಕಿಂತ ಮೂರು ದಿನ
ಮೊದಲು (2027-06-11), ಆದ್ದರಿಂದ ನೀತಿಯಿಂದ ಲೆಕ್ಕಿಸಿದ
ದಿನಾಂಕವು ನಿಜವಾದ ದಿನಾಂಕಕ್ಕಿಂತ ನಂತರವಾಗಿರಬಹುದು. ದಾಖಲೆ ಖಾತರಿಪಡಿಸುವ ಸಂದರ್ಭದಲ್ಲಷ್ಟೇ
ಕೆಳಮಿತಿಯನ್ನು ನಮೂದಿಸಿ ಮತ್ತು ಆ ದಾಖಲೆಯನ್ನು ಸಾಕ್ಷ್ಯದಲ್ಲಿ ಹೆಸರಿಸಿ.

ಮಾತ್ರ `GenerallyAvailable` (ಅಥವಾ `GA`) ಉತ್ತೀರ್ಣವಾಗುತ್ತವೆ. Models API ಕೂಡ
`Stable`ಎಂದು ವರದಿ ಮಾಡಬಹುದು; ಪೂರ್ವಪರಿಶೀಲನೆಯು ಇದನ್ನು ಪರಿಶೀಲಿಸಲಾಗಿಲ್ಲ ಎಂದು ಪರಿಗಣಿಸುತ್ತದೆ: ನಿವೃತ್ತಿ ವೇಳಾಪಟ್ಟಿಯಲ್ಲಿ ಹಂತವನ್ನು ಖಚಿತಪಡಿಸಿ ಮತ್ತು
ಅದನ್ನು `GenerallyAvailable` ಸಾಕ್ಷ್ಯದೊಂದಿಗೆ ದಾಖಲಿಸಿ.

### ಇನ್‌ಪುಟ್‌ಗಳು

ಎರಡು JSON ಫೈಲ್‌ಗಳು. ಇದರಲ್ಲಿರುವ ಮಾದರಿ ಫೈಲ್‌ಗಳು `fixtures/lifecycle/` ಪ್ರತಿಯೊಂದು ಕ್ಷೇತ್ರವನ್ನೂ ತೋರಿಸುತ್ತವೆ.

ಇನ್‌ವೆಂಟರಿ ಒಂದು ವಸ್ತುವಾಗಿದ್ದು, ಅದರಲ್ಲಿ `samples` ಪಟ್ಟಿ ಇರುತ್ತದೆ (ಸರಳ ಪಟ್ಟಿಯೂ ಕೆಲಸ ಮಾಡುತ್ತದೆ), ಪ್ರತಿ ರವಾನಿಸಲಾದ ಮಾದರಿ ವಿಷಯಕ್ಕೆ ಒಂದು
ನಮೂದು ಇರುತ್ತದೆ:

| ಕ್ಷೇತ್ರ | ಅರ್ಥ |
|---|---|
| `sample_path` | ಮಾದರಿಯನ್ನು ಬಳಸುವ ನೋಟ್‌ಬುಕ್, ಸ್ಕ್ರಿಪ್ಟ್ ಅಥವಾ ಪಾಠದ ಫೈಲ್. |
| `publisher` | ಐಚ್ಛಿಕ. ಮಾದರಿಯ ಪ್ರಕಾಶಕರು. |
| `model` | ಒದಗಿಸುವವರು ಪ್ರಕಟಿಸಿದ ಮಾದರಿಯ ಹೆಸರು. |
| `version` | ಪರಿಶೀಲಿಸಲಾದ ನಿಖರ ಆವೃತ್ತಿ. `latest`, `default`, `auto` ಮತ್ತು ಖಾಲಿ ಮೌಲ್ಯವನ್ನು ತಿರಸ್ಕರಿಸಲಾಗುತ್ತದೆ. |
| `location` | ನಿಯೋಜನೆಯ Azure ಪ್ರದೇಶ. |
| `deployment_type` | ನಿಯೋಜನೆಯ SKU; ಉದಾಹರಣೆಗೆ `GlobalStandard`. |
| `upgrade_policy` | `NoAutoUpgrade` (`None` ಇದೂ ಅಂಗೀಕಾರಾರ್ಹ). ನಿಯೋಜನೆಯನ್ನು ಬೇರೆ ಆವೃತ್ತಿಗೆ ಕೊಂಡೊಯ್ಯಬಹುದಾದ ನೀತಿಯನ್ನು ತಿರಸ್ಕರಿಸಲಾಗುತ್ತದೆ. |
| `resolved_version` | ಐಚ್ಛಿಕ. ನಿಯೋಜನೆಯು ಈಗ ಒದಗಿಸುತ್ತಿರುವ ಆವೃತ್ತಿ. ಇದರ ಮೌಲ್ಯವು `version` ಇದಕ್ಕಿಂತ ಭಿನ್ನವಾಗಿದ್ದರೆ, ಅಲಿಯಾಸ್ ಬದಲಾಗಿದೆ ಎಂದು ತಿರಸ್ಕರಿಸಲಾಗುತ್ತದೆ. |
| `dependencies` | ಐಚ್ಛಿಕ. ಅಡಗಿದ ಅವಲಂಬನೆಗಳು; ಪ್ರತಿಯೊಂದರಲ್ಲೂ `role` ಮತ್ತು ಅದೇ ಸಂಯೋಜನೆಯ ಕ್ಷೇತ್ರಗಳಿರುತ್ತವೆ; ಉದಾಹರಣೆಗೆ ಮೌಲ್ಯಮಾಪಕ ಮಾದರಿ. |

ಜೀವನಚಕ್ರ ಡೇಟಾವು ಒಂದು ವಸ್ತುವಾಗಿದ್ದು, ಅದರಲ್ಲಿ `records` ಪಟ್ಟಿ ಇರುತ್ತದೆ (ಸರಳ ಪಟ್ಟಿಯೂ ಕೆಲಸ ಮಾಡುತ್ತದೆ)
ಮತ್ತು `authenticated`:

| ಕ್ಷೇತ್ರ | ಅರ್ಥ |
|---|---|
| `model`, `version`, `location`, `deployment_type` | ದಾಖಲೆ ವಿವರಿಸುವ ಸಂಯೋಜನೆ. ಬೇರೆ ಪ್ರದೇಶ ಅಥವಾ ನಿಯೋಜನೆ ಪ್ರಕಾರದ ದಾಖಲೆಯು ಇದಕ್ಕೆ ಸಾಕ್ಷ್ಯವಲ್ಲ. |
| `cloud`, `fine_tuned` | ಕೆಳಮಿತಿಯನ್ನು ಅನುಮತಿಸಲು ಇವೆರಡೂ ಬೇಕು: `public` ಮತ್ತು `false`. |
| `stage` | `GenerallyAvailable` ಅಥವಾ `GA` ಉತ್ತೀರ್ಣವಾಗುತ್ತದೆ. `Preview` ಮತ್ತು `Legacy` ಇವುಗಳನ್ನು ಹೊರಗಿಡಲಾಗುತ್ತದೆ; ಹಾಗೆಯೇ `Deprecating`, `Deprecated` ಮತ್ತು `Retired`. |
| `deprecation_date`, `retirement_date` | ಈ ರೀತಿಯ ದಿನಾಂಕವನ್ನು `2027-06-08` ಅಥವಾ ದಿನಾಂಕ ಮತ್ತು ಸಮಯವನ್ನು ಸೂಚಿಸುತ್ತದೆ. ಕಾಣೆಯಾದ ಅಥವಾ ಅಮಾನ್ಯ ಮೌಲ್ಯವನ್ನು ಪರಿಶೀಲಿಸಲಾಗಿಲ್ಲ ಎಂದು ಪರಿಗಣಿಸಲಾಗುತ್ತದೆ. |
| `deprecation_lower_bound`, `retirement_lower_bound` | `true` ದಿನಾಂಕವು ಕೇವಲ ಕೆಳಮಿತಿಯಾಗಿರುವಾಗ. |
| `deprecation_evidence`, `retirement_evidence` | ಪ್ರತಿಯೊಂದು ದಿನಾಂಕ ಎಲ್ಲಿಂದ ಬಂದಿದೆ ಎಂಬ ಪಠ್ಯ. ಕಡ್ಡಾಯ. |
| `sources` | ಕನಿಷ್ಠ ಒಂದು ಮೂಲ: ದಸ್ತಾವೇಜಿನ ಲಿಂಕ್ ಅಥವಾ ಚಲಾಯಿಸಿದ ಕಮಾಂಡ್. |
| `checked_utc` | ಡೇಟಾವನ್ನು ಓದಿದ UTC ದಿನಾಂಕ. ಉಲ್ಲೇಖ ದಿನಾಂಕಕ್ಕಿಂತ ಒಂದು ಕ್ಯಾಲೆಂಡರ್ ತಿಂಗಳಿಗಿಂತ ಹೆಚ್ಚು ಹಳೆಯದಾದ ಪರಿಶೀಲನೆ ಹಳೆಯದು. |
| `authenticated` | ಸ್ವಯಂ ಘೋಷಿತ: ಪೂರ್ವಪರಿಶೀಲನೆಯು ಇದನ್ನು ಪರಿಶೀಲಿಸಲು ಸಾಧ್ಯವಿಲ್ಲ. `false` ಎಂದರೆ ಡೇಟಾವನ್ನು ಸೈನ್ ಇನ್ ಮಾಡದೆ ರಫ್ತು ಮಾಡಲಾಗಿದೆ; ಇದು ಸಾಕ್ಷ್ಯವಲ್ಲ ಮತ್ತು ಚಲಾವಣೆ ಕಾರ್ಯಗತಗೊಳಿಸಲಾಗಿಲ್ಲ. |

### ಚಲಾಯಿಸಿ

ಪ್ರತಿದಿನವೂ ಫಲಿತಾಂಶ ಒಂದೇ ಆಗಿರಲು `--reference-date` ಅನ್ನು ನೀಡಿ; ಬಿಟ್ಟುಬಿಟ್ಟರೆ
ಇಂದಿನ UTC ದಿನಾಂಕವನ್ನು ಬಳಸುತ್ತದೆ.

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

ರಿಗ್ರೆಶನ್ ಇನ್‌ವೆಂಟರಿಯಲ್ಲಿ `gpt-5.2` ಆವೃತ್ತಿಯಿದೆ `2025-12-11`, `gpt-4o-mini`
ಆವೃತ್ತಿಯಿದೆ `2024-07-18` ಮತ್ತು ಅಸಮ್ಮತಿ ದಿನಾಂಕವು ಕೇವಲ
ವೇಳಾಪಟ್ಟಿಯ ಅಡಿಟಿಪ್ಪಣಿಯಲ್ಲಿರುವ Mistral ಮಾದರಿಯಿದೆ. ಆ ದಿನಾಂಕದಂದು ಮೂರನ್ನೂ ತಿರಸ್ಕರಿಸಲಾಗುತ್ತದೆ:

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

ಸೈನ್ ಇನ್ ಮಾಡದೆ ರಫ್ತು ಮಾಡಿದ ಡೇಟಾ ಸಾಕ್ಷ್ಯವಲ್ಲ. ಚಲಾವಣೆ ಕಾರ್ಯಗತಗೊಳಿಸಲಾಗಿಲ್ಲ
ಮತ್ತು ಯಾವುದೇ ನೆಟ್‌ವರ್ಕ್ ಕರೆ ಮಾಡುವುದಿಲ್ಲ:

```powershell
python etc/model-preflight/lifecycle_preflight.py --inventory etc/model-preflight/fixtures/lifecycle/inventory_eligible.json --lifecycle etc/model-preflight/fixtures/lifecycle/records_unauthenticated.json --reviewer "Your Name" --reference-date 2026-12-11
```

```text
Lifecycle preflight: reference date 2026-12-11, cutoff 2027-06-11
Decision: NOT EXECUTED. Nothing was checked and no network call was made.
  - no_lifecycle_data: There are no lifecycle records, so nothing can be evidenced.
  - not_authenticated: The lifecycle data was exported without signing in; it is not evidence.
```

ನಿಮ್ಮದೇ ಮಾದರಿ ವಿಷಯಗಳನ್ನು ಪರಿಶೀಲಿಸಲು, ಅದೇ ಕಮಾಂಡ್‌ಗೆ ನಿಮ್ಮದೇ ಫೈಲ್‌ಗಳನ್ನು ನೀಡಿ:

```powershell
python etc/model-preflight/lifecycle_preflight.py --inventory my-inventory.json --lifecycle my-lifecycle.json --reviewer "Your Name"
```

ಖಾಲಿ ಇನ್‌ವೆಂಟರಿ, ಕಾಣೆಯಾದ ಅಥವಾ ಓದಲು ಸಾಧ್ಯವಾಗದ ಫೈಲ್ ಮತ್ತು ಯಾವುದೇ ದಾಖಲೆಗಳಿಲ್ಲದ ಜೀವನಚಕ್ರ ಫೈಲ್‌ಗಳನ್ನು ಕೂಡ
ಕಾರ್ಯಗತಗೊಳಿಸಲಾಗಿಲ್ಲ ಎಂದು ಪರಿಗಣಿಸಲಾಗುತ್ತದೆ, ಏಕೆಂದರೆ ಯಾವುದನ್ನೂ ಪರಿಶೀಲಿಸಿಲ್ಲ.

### ಫಲಿತಾಂಶವನ್ನು ಓದಿ

ಪ್ರತಿಯೊಂದು ಮಾದರಿ ವಿಷಯಕ್ಕೂ JSON `review_records` ಪಟ್ಟಿಯಲ್ಲಿ ಒಂದು ಪರಿಶೀಲನಾ ದಾಖಲೆ ಇರುತ್ತದೆ. ಆ
ದಾಖಲೆಯನ್ನು ಪುಲ್ ರಿಕ್ವೆಸ್ಟ್‌ಗೆ ಅಂಟಿಸಿ.

| ಪರಿಶೀಲನಾ ದಾಖಲೆಯ ಕ್ಷೇತ್ರ | JSON ಕೀ |
|---|---|
| ಮಾದರಿ ವಿಷಯದ ಪಥ | `sample_path` |
| ಮಾದರಿ ಮತ್ತು ಆವೃತ್ತಿ | `model`, `version` ಮತ್ತು `resolved_version` |
| ಸ್ಥಳ | `location` ಮತ್ತು `deployment_type` |
| ಹಂತ | `stage` |
| ಎರಡೂ ಮೈಲಿಗಲ್ಲುಗಳಿಗೆ ಸಾಕ್ಷ್ಯ | `deprecation.evidence` ಮತ್ತು `retirement.evidence`, ಪ್ರತಿಯೊಂದಕ್ಕೂ ಅದರದೇ `date` ಮತ್ತು `basis` (`exact` ಅಥವಾ `lower_bound`) |
| ಮೂಲಗಳು | `sources` |
| UTC ಪರಿಶೀಲನಾ ದಿನಾಂಕ | `checked_utc` |
| ಪರಿಶೀಲಕರು | `reviewer` |
| ಕಡಿತ ದಿನಾಂಕ | `cutoff` |
| ನಿರ್ಧಾರ | `decision`, `rejection_kind` ಮತ್ತು `reasons` |
| ಮುಂದಿನ ಪರಿಶೀಲನೆ | `next_review`: ಉಲ್ಲೇಖ ದಿನಾಂಕದಿಂದ ಒಂದು ತಿಂಗಳ ನಂತರ, ಅಥವಾ ಮೈಲಿಗಲ್ಲು ಕಾಲಾವಧಿಯೊಳಗೆ ಬರಲಿರುವಾಗ ಅದಕ್ಕಿಂತ ಮೊದಲು. ಸ್ವೀಕರಿಸಿದ ಮಾದರಿ ವಿಷಯಕ್ಕಷ್ಟೇ ಮುಂದಿನ ಪರಿಶೀಲನೆ ಇರುತ್ತದೆ. |

ಮೇಲ್ಮಟ್ಟದ ಕೀ `network_calls` ಯಾವಾಗಲೂ `0`ಆಗಿರುತ್ತದೆ. ಇದು ಸ್ಥಿರ ಮೌಲ್ಯ;
ಅಳತೆಯಲ್ಲ: ಯಾವ ಉಪಕರಣವೂ ನೆಟ್‌ವರ್ಕಿಂಗ್ ಮಾಡ್ಯೂಲ್ ಅನ್ನು ಆಮದು ಮಾಡಿಕೊಳ್ಳುವುದಿಲ್ಲ
ಮತ್ತು ಚಲಾವಣೆ ಯಾವುದೇ ಸಾಕೆಟ್ ತೆರೆಯುವುದಿಲ್ಲ ಎಂಬುದನ್ನು ಗಾರ್ಡ್ ಪರೀಕ್ಷೆಗಳು ಪರಿಶೀಲಿಸುತ್ತವೆ.

### ಡೇಟಾವನ್ನು ಓದಲು ಮಾತ್ರ ಸಂಗ್ರಹಿಸಿ

ಓದಲು ಮಾತ್ರ ಇರುವ ಮೂಲಗಳನ್ನು ಬಳಸಿ ಮತ್ತು ಅವುಗಳನ್ನು `sources`:

- ನಲ್ಲಿ ಹೆಸರಿಸಿ. Microsoft Learn ನಲ್ಲಿರುವ ಮಾದರಿ ನಿವೃತ್ತಿ ವೇಳಾಪಟ್ಟಿ ಮತ್ತು ನಿವೃತ್ತಿ ನೀತಿ:
  <https://learn.microsoft.com/azure/foundry/openai/concepts/model-retirement-schedule>
  ಮತ್ತು
  <https://learn.microsoft.com/azure/foundry/openai/concepts/model-retirements>.
- ಪ್ರದೇಶವಾರು ಮಾದರಿ ಪಟ್ಟಿ (Models - List, API 2024-10-01), ಇದು ವರದಿ ಮಾಡುತ್ತದೆ
  `lifecycleStatus` ಮತ್ತು `deprecation.inference`, ನಿವೃತ್ತಿ ದಿನಾಂಕವನ್ನು:
  <https://learn.microsoft.com/rest/api/aiservices/accountmanagement/models/list>.
  Azure CLI ಕ್ವೆರಿಯು `az cognitiveservices model list --location <region>`
  ಪ್ರದೇಶವಾರು ಮಾದರಿ ಮೆಟಾಡೇಟಾವನ್ನು ಓದುತ್ತದೆ. ಈ ಉಪಕರಣಕ್ಕಾಗಿ ಅದರ ಔಟ್‌ಪುಟ್ ರಚನೆಯನ್ನು ಪರಿಶೀಲಿಸಿಲ್ಲ,
  ಆದ್ದರಿಂದ ಮೌಲ್ಯಗಳನ್ನು ಕೈಯಾರೆ JSON ಗೆ ನಕಲಿಸಿ, ಕಮಾಂಡ್ ಅನ್ನು
  ಮೂಲವಾಗಿ ಹೆಸರಿಸಿ.

Learn ಅನುಮತಿಗಳ ಉಲ್ಲೇಖದ ಪ್ರಕಾರ, ಮಾದರಿಗಳನ್ನು ಪಟ್ಟಿ ಮಾಡಲು
`Microsoft.CognitiveServices/locations/models/read` ಮತ್ತು ನಿಯೋಜನೆಗಳನ್ನು ಪಟ್ಟಿ ಮಾಡಲು
ಅಗತ್ಯವಿದೆ `Microsoft.CognitiveServices/accounts/deployments/read`. ಅಂತರ್ನಿರ್ಮಿತ
Reader ಪಾತ್ರವು ನಿಯಂತ್ರಣ ಸಮತಲದಲ್ಲಿ `*/read` ಅನುಮತಿಯನ್ನು ಹೊಂದಿರುವುದರಿಂದ, ಎರಡಕ್ಕೂ ಸಾಕಾಗುತ್ತದೆ. ಈ ಮಾಹಿತಿ
ದಸ್ತಾವೇಜಿನಿಂದ ಬಂದಿದೆ; ಚಂದಾದಾರಿಕೆಯಲ್ಲಿ ಇದನ್ನು ಚಲಾಯಿಸಿಲ್ಲ.

ಈ ಫೈಲ್‌ಗಳಲ್ಲಿ ಕೀಗಳು, ಟೋಕನ್‌ಗಳು, ಟೆನಂಟ್ ಅಥವಾ ಚಂದಾದಾರಿಕೆ IDಗಳು, ಅಥವಾ ಎಂಡ್‌ಪಾಯಿಂಟ್‌ಗಳನ್ನು ಎಂದಿಗೂ ಸೇರಿಸಬೇಡಿ.
ಪರೀಕ್ಷೆಗಳು ಈ ಫೋಲ್ಡರ್‌ನ ಫೈಲ್‌ಗಳಲ್ಲಿ GUIDಗಳು, Azure ಸಂಪನ್ಮೂಲ ಪಥಗಳು ಮತ್ತು
ಎಂಡ್‌ಪಾಯಿಂಟ್ ಹೋಸ್ಟ್ ಹೆಸರುಗಳು, ಬೇಯರರ್ ಟೋಕನ್‌ಗಳು, ಕೀಗಳಂತಿರುವ ಸ್ಟ್ರಿಂಗ್‌ಗಳು ಮತ್ತು ಬಳಕೆದಾರರ ಪ್ರೊಫೈಲ್ ಪಥಗಳನ್ನು ಹುಡುಕುತ್ತವೆ,
ಆದರೆ ನಿಮ್ಮದೇ ಫೈಲ್‌ಗಳನ್ನು ಅವು ಪರಿಶೀಲಿಸಲು ಸಾಧ್ಯವಿಲ್ಲ.

### ಹಂಚಿಕೆಯ ನಿಯೋಜನೆಯನ್ನು ಪರಿಶೀಲಿಸಿ (ಬೋಧಕರು)

ಒಂದು ತರಗತಿಯು ಪ್ರಾಜೆಕ್ಟ್ ಸಂಪರ್ಕ ಅಥವಾ ಗೇಟ್‌ವೇ ಮೂಲಕ ಬಳಸುವ ನಿಯೋಜನೆಯೇ ಹಂಚಿಕೆಯ ನಿಯೋಜನೆ.
ಈ ಹಂತಗಳು ಮೆಟಾಡೇಟಾವನ್ನು ಮಾತ್ರ ಓದುತ್ತವೆ:

1. ನಿಯೋಜನೆಯ ಮಾದರಿ ಹೆಸರು, ಆವೃತ್ತಿ ಮತ್ತು ಪ್ರಕಾಶಕರನ್ನು ಓದಿ (`properties.model`),
   ಅದರ SKU ಅನ್ನು (`sku.name`) ಮತ್ತು ಅದರ ಅಪ್‌ಗ್ರೇಡ್ ಆಯ್ಕೆಯನ್ನು (`properties.versionUpgradeOption`).
   Deployments - List ಉಲ್ಲೇಖ (API 2024-10-01) ಅವುಗಳನ್ನು ಹೀಗೆ ವಿವರಿಸುತ್ತದೆ:
   <https://learn.microsoft.com/rest/api/aiservices/accountmanagement/deployments/list>.
   ನಿಯೋಜನೆಗಳನ್ನು ಪಟ್ಟಿ ಮಾಡುವ Azure CLI ಆಜ್ಞೆಯನ್ನು ಇಲ್ಲಿ ಪರಿಶೀಲಿಸಲಾಗಿಲ್ಲ.
2. ಒಂದು ಇನ್‌ವೆಂಟರಿ ನಮೂದನ್ನು ಬರೆಯಿರಿ. `deployment_type` SKU ಹೆಸರು. ನೀವು ಪರಿಶೀಲಿಸಿದ
   ಆವೃತ್ತಿಯನ್ನು ಇದರಲ್ಲಿ ಇರಿಸಿ `version` ಮತ್ತು ನಿಯೋಜನೆಯು ಈಗ ನೀಡುತ್ತಿರುವ ಆವೃತ್ತಿಯನ್ನು
   ಇದರಲ್ಲಿ `resolved_version`ಇರಿಸಿ; ಹೊಂದಿಕೆಯಾಗದಿದ್ದರೆ ತಿರಸ್ಕರಿಸಲಾಗುತ್ತದೆ. ಅಪ್‌ಗ್ರೇಡ್ ನೀತಿ
   `NoAutoUpgrade`: `OnceNewDefaultVersionAvailable` ಆಗಿರಬೇಕು ಮತ್ತು
   `OnceCurrentVersionExpired` ನಿಯೋಜನೆಯನ್ನು ಮತ್ತೊಂದು ಆವೃತ್ತಿಗೆ ಬದಲಾಯಿಸಬಹುದು, ಮತ್ತು
   ಸ್ಪಷ್ಟ ಆವೃತ್ತಿಯನ್ನು ಸೂಚಿಸದ ನಿಯೋಜನೆಗೆ ಬದಲಾಯಿಸಬಹುದಾದ ಡೀಫಾಲ್ಟ್ ದೊರೆಯುತ್ತದೆ.
3. ಮರೆಮಾಡಿರುವ ಅವಲಂಬನೆಗಳನ್ನು ಪಟ್ಟಿ ಮಾಡಿ (ಗ್ರೇಡರ್‌ಗಳು, ಟೂಲ್ ಮಾದರಿಗಳು, ಏಜೆಂಟ್ ವ್ಯಾಖ್ಯಾನಗಳು,
   ರೌಟರ್‌ಗಳು) ಇವುಗಳನ್ನು `dependencies`.
4. ಪ್ರಾಜೆಕ್ಟ್ ಸಂಪರ್ಕ ಅಥವಾ ಗೇಟ್‌ವೇ ಮಾದರಿಯ ಮುಂದೆ ಇದ್ದರೆ, ಪರಿಶೀಲಿಸಿ
   ಎರಡೂ ತುದಿಗಳನ್ನು ಮತ್ತು ನಿಜವಾದ ಬ್ಯಾಕೆಂಡ್ ಆವೃತ್ತಿಯನ್ನು. ಸಂಪರ್ಕ ಕೆಲಸ ಮಾಡುತ್ತದೆ ಎಂದರೆ ಮಾದರಿಗೆ
   ಅನುಮೋದನೆ ಇದೆ ಎಂದರ್ಥವಲ್ಲ.
5. ಯಾವುದೇ ಆವೃತ್ತಿ, ಪ್ರದೇಶ ಅಥವಾ SKU ಬದಲಾವಣೆಯ ನಂತರ, ಒದಗಿಸುವವರ
   ಸೂಚನೆಯ ನಂತರ ಮತ್ತು ಪ್ರತಿ ತಿಂಗಳು ಪೂರ್ವಪರಿಶೀಲನೆಯನ್ನು ಮತ್ತೆ ಚಲಾಯಿಸಿ.

## Foundry Local ಪೂರ್ವಪರಿಶೀಲನೆ

### ಇದು ಏನನ್ನು ಪರಿಶೀಲಿಸುತ್ತದೆ

ಪರಿಶೀಲನೆಗಳು ಈ ಕ್ರಮದಲ್ಲಿ ನಡೆಯುತ್ತವೆ. Python ಮತ್ತು SDK ಪರಿಸರದಿಂದ ಬರುತ್ತವೆ,
ಕ್ಯಾಟಲಾಗ್ ಪರಿಶೀಲನೆಗಳು ಉಳಿಸಿದ ಎರಡು ಕ್ಯಾಟಲಾಗ್ ಫೈಲ್‌ಗಳಿಂದ, ಮತ್ತು ಪ್ರೋಬ್ ನೇರ ಚಾಲನೆಯಿಂದ ಬರುತ್ತದೆ:

1. Python 3.11ರಿಂದ 3.14ರವರೆಗೆ ಇರಬೇಕು; ಇದು ಪಿನ್ ಮಾಡಿದ SDKಯ ವ್ಯಾಪ್ತಿ.
2. ಸ್ಥಾಪಿಸಲಾದ `foundry-local-sdk` ನಿಖರವಾಗಿ ಪಿನ್ ಮಾಡಿದ ಬಿಡುಗಡೆಯೇ ಆಗಿರಬೇಕು.
3. ಅಲಿಯಾಸ್ ಕ್ಯಾಟಲಾಗ್‌ನಲ್ಲಿರಬೇಕು. ಬೇರೆ ಯಾವುದೇ ಮಾದರಿಯನ್ನು ಬದಲಿಯಾಗಿ ಬಳಸುವುದಿಲ್ಲ.
4. ಅಲಿಯಾಸ್ ಮತ್ತು ಅದರ CPU ರೂಪಾಂತರವು `Public` ಮೂಲದಿಂದ ಬಂದಿರಬೇಕು; ಅದರಲ್ಲಿ
   `apache-2.0` ಅಥವಾ `MIT` ಪರವಾನಗಿ ಇರಬೇಕು, ಮತ್ತು CPU ರೂಪಾಂತರವು ಡೌನ್‌ಲೋಡ್ ಗಾತ್ರವನ್ನು ಪಟ್ಟಿ ಮಾಡಿರಬೇಕು. ಆ
   ಗಾತ್ರವನ್ನು ವರದಿ ಮಾಡಲಾಗುತ್ತದೆ; ಹೀಗಾಗಿ ಯಾವುದೇ ಡೌನ್‌ಲೋಡ್‌ಗೂ ಮುನ್ನ ಕಲಿಯುವವರು ಅದನ್ನು ನೋಡಬಹುದು.
5. ಏಜೆಂಟ್ ಪಾಠಕ್ಕೆ ಕ್ಯಾಟಲಾಗ್‌ನ tool-calling ಫ್ಲ್ಯಾಗ್ true ಆಗಿರಬೇಕು. ಫ್ಲ್ಯಾಗ್ false
   ಆಗಿರುವುದೂ, ಕ್ಯಾಟಲಾಗ್ ಅದನ್ನು ವರದಿ ಮಾಡದಿರುವುದೂ ಅನರ್ಹವಾಗಿಸುತ್ತದೆ.
6. ಪ್ರೋಬ್ ಪಾಸಾಗಬೇಕು. ಫ್ಲ್ಯಾಗ್‌ನ ಆಧಾರದ ಮೇಲೆ ಅಲ್ಲ, ಮಾದರಿ ಏನು ಮಾಡುತ್ತದೆ ಎಂಬುದರ ಆಧಾರದ ಮೇಲೆ ಅದನ್ನು ಅಂಗೀಕರಿಸಲಾಗುತ್ತದೆ: ಮಾದರಿ
   ಫ್ಲ್ಯಾಗ್ true ಎಂದು ವರದಿ ಮಾಡಿದರೂ tool round trip ವಿಫಲವಾಗಬಹುದು. ಚಾಟ್ ಪಾಠಕ್ಕೆ
   ಸಂಕ್ಷಿಪ್ತ ಉತ್ತರ ಬೇಕು; ಏಜೆಂಟ್ ಪಾಠಕ್ಕೆ tool round trip ಬೇಕು.

ಇಲ್ಲದಿದ್ದರೆ `--live` ಪ್ರೋಬ್ ಇರುವುದಿಲ್ಲ; ಆದ್ದರಿಂದ ಉತ್ತಮ ಫಲಿತಾಂಶ NOT EXECUTED
(`probe_not_run`ಅಥವಾ `sdk_not_installed` SDK ಇಲ್ಲದಿದ್ದರೆ)ಆಗಿರುತ್ತದೆ. ಪಾಸಾದ
ಪ್ರೋಬ್ ಮಾತ್ರ ACCEPTED ಆಗುತ್ತದೆ. ತಿರಸ್ಕಾರವು ಯಾವಾಗಲೂ NOT EXECUTED ಕಾರಣಕ್ಕಿಂತ ಮೇಲುಗೈ ಸಾಧಿಸುತ್ತದೆ, ಮತ್ತು ಎರಡನ್ನೂ
ಪಟ್ಟಿಮಾಡಲಾಗುತ್ತದೆ.

ಇಲ್ಲಿ ಅಲಿಯಾಸ್ ಇಲ್ಲದಿದ್ದರೆ ಅದನ್ನು ತಿರಸ್ಕರಿಸಲಾಗುತ್ತದೆ. ಪಾಠದಲ್ಲಿ, ರನ್ ಸಮಯದಲ್ಲಿ ಕೋಡ್‌ನಲ್ಲೇ ಅಲಿಯಾಸ್ ಪರಿಹರಿಸಿ
ಸ್ಪಷ್ಟ ಸಂದೇಶದೊಂದಿಗೆ ಬಿಟ್ಟುಬಿಡಿ; ಬೇರೆ ಮಾದರಿಯನ್ನು ಎಂದಿಗೂ ಬದಲಿಯಾಗಿ ಬಳಸಬೇಡಿ.

### ಕ್ಯಾಟಲಾಗ್ ಉಳಿಸಿ

ಈ ಟೂಲ್ Foundry Local CLIಯಿಂದ ಉಳಿಸಿದ ಎರಡು ಫೈಲ್‌ಗಳಿಂದ ಕ್ಯಾಟಲಾಗ್ ಓದುತ್ತದೆ:

```powershell
foundry model list -o json | Out-File -Encoding utf8 aliases.json
foundry model list --variants -o json | Out-File -Encoding utf8 variants.json
```

ಆ CLIಯ ಮೊದಲ ಚಾಲನೆಯು Foundry Local ಸೇವೆಯನ್ನು ಪ್ರಾರಂಭಿಸುತ್ತದೆ ಮತ್ತು ಕಾರ್ಯಗತಗೊಳಿಸುವ
ಪ್ರೊವೈಡರ್‌ಗಳನ್ನು ಡೌನ್‌ಲೋಡ್ ಮಾಡಬಹುದು. ಪೂರ್ವಪರಿಶೀಲನೆ ಎಂದಿಗೂ CLI ಚಲಾಯಿಸುವುದಿಲ್ಲ. Windows PowerShell 5.1
ಇದಕ್ಕೆ ಮರುನಿರ್ದೇಶಿಸಿದಾಗ UTF-16 ಬರೆಯುತ್ತದೆ `>`; ಟೂಲ್ UTF-8 ಮಾತ್ರ ಓದುತ್ತದೆ ಮತ್ತು ಊಹಿಸುವ ಬದಲು
`catalog_unreadable` ಎಂದು ವರದಿ ಮಾಡುತ್ತದೆ.

### ಇದನ್ನು ಚಲಾಯಿಸಿ

ಕ್ಯಾಟಲಾಗ್ ಫ್ಲ್ಯಾಗ್ false ಆಗಿರುವ ಅಲಿಯಾಸ್‌ನಲ್ಲಿನ ಏಜೆಂಟ್ ಪಾಠ:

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

ಪರಿಶೀಲಿಸಿದ ದಿನಾಂಕವು UTCಯಲ್ಲಿನ ಇಂದಿನ ದಿನಾಂಕ. ಈ ಯಂತ್ರದಲ್ಲಿ Foundry Local ಇಲ್ಲ, ಆದ್ದರಿಂದ
ತಿರಸ್ಕಾರವನ್ನು NOT EXECUTED ಕಾರಣದ ಪಕ್ಕದಲ್ಲಿ ಪಟ್ಟಿ ಮಾಡಲಾಗಿದೆ. Foundry Local ಇಲ್ಲದ ಯಂತ್ರದಲ್ಲಿ
ಎಲ್ಲ ಕ್ಯಾಟಲಾಗ್ ಪರಿಶೀಲನೆಗಳನ್ನು ಪಾಸಾಗುವ ಅಲಿಯಾಸ್‌ಗೆ NOT EXECUTED ಫಲಿತಾಂಶ ಬರುತ್ತದೆ; ಇದು
ಎಂದಿಗೂ ವಿಫಲತೆ ಅಥವಾ ಡೌನ್‌ಲೋಡ್ ಎಂದರ್ಥವಲ್ಲ:

```powershell
python etc/model-preflight/foundry_local_preflight.py --alias qwen2.5-0.5b --lesson agent --catalog-aliases etc/model-preflight/fixtures/foundry_local/aliases.json --catalog-variants etc/model-preflight/fixtures/foundry_local/variants.json
```

```text
Foundry Local preflight: alias qwen2.5-0.5b, agent lesson, checked 2026-12-11 (UTC)
  CPU variant qwen2.5-0.5b-instruct-generic-cpu:4, download 822 MB, licence apache-2.0, tool flag True
  - NOT EXECUTED, sdk_not_installed: foundry-local-sdk is not installed, so there is no Foundry Local here.
Decision: NOT EXECUTED. Nothing was proven and nothing was downloaded.
```

### Python ಮತ್ತು SDK

| Python | ಸ್ಥಾಪಿಸಲಾದ SDK | ಫಲಿತಾಂಶ |
|---|---|---|
| 3.11ರಿಂದ 3.14ರವರೆಗೆ | `foundry-local-sdk` 2.4.1 | ಕ್ಯಾಟಲಾಗ್ ಪರಿಶೀಲನೆಗಳೊಂದಿಗೆ ಮುಂದುವರಿಯಿರಿ. |
| 3.11ರಿಂದ 3.14ರವರೆಗೆ | ಬೇರೆ ಯಾವುದೇ ಆವೃತ್ತಿ | REJECTED, `sdk_outside_pin`. |
| 3.11ರಿಂದ 3.14ರವರೆಗೆ | ಯಾವುದೂ ಇಲ್ಲ | NOT EXECUTED, `sdk_not_installed`. |
| 3.15 ಅಥವಾ ನಂತರದ್ದು, ಇಲ್ಲವೇ 3.11ಕ್ಕಿಂತ ಹಳೆಯದು | ಏನಾದರೂ | REJECTED, `python_version_unsupported`. |

ಪಾಠದ requirements ನಲ್ಲಿ SDKಯನ್ನು ಹೀಗೆ ಪಿನ್ ಮಾಡಿ:

```text
foundry-local-sdk==2.4.1; python_version < "3.15"
```

2.4.1 ಮತ್ತು 2.5.0 wheel‌ಗಳು `Requires-Python: <3.15,>=3.11`ಎಂದು ಘೋಷಿಸುತ್ತವೆ. ಈ
ಗುರುತು ಇಲ್ಲದಿದ್ದರೆ, Python 3.15ರಲ್ಲಿನ pip ಮೌನವಾಗಿ ಹಳೆಯ 1.2.x ಸರಣಿಯನ್ನು ಆಯ್ಕೆಮಾಡುತ್ತದೆ (1.2.4 ಅನ್ನು
ನೋಡಲಾಗಿದೆ) ವಿಫಲವಾಗುವ ಬದಲು. ಈ ಗುರುತಿದ್ದರೆ, pip ಸ್ಪಷ್ಟವಾಗಿ ವಿಫಲವಾಗುತ್ತದೆ. ಎಂದಿಗೂ
`pip install foundry-local`ಚಲಾಯಿಸಬೇಡಿ: ಆ ಹೆಸರು ಸಂಬಂಧವಿಲ್ಲದ ಮೂರನೇ ವ್ಯಕ್ತಿಯ placeholder ಆಗಿದೆ.
ನಿಮ್ಮ ಸಂಸ್ಥೆ ಅನುಮೋದಿಸಿದ ಪ್ಯಾಕೇಜ್ ಮೂಲದಿಂದ ಸ್ಥಾಪಿಸಿ. ಪೂರ್ವಪರಿಶೀಲನೆಯು
pip ಗಿಂತ ಹೆಚ್ಚು ಕಟ್ಟುನಿಟ್ಟಾಗಿದೆ `==`: ಮುಂಗಡ-ಬಿಡುಗಡೆ, ನಂತರದ-ಬಿಡುಗಡೆ ಅಥವಾ ಸ್ಥಳೀಯ ಆವೃತ್ತಿ; ಉದಾಹರಣೆಗೆ
`2.4.1+cpu` ಇವುಗಳನ್ನು `sdk_outside_pin`.

ಪಿನ್ ಆಯ್ಕೆಮಾಡಿದಾಗ ದಾಖಲಿಸಿದ ಸ್ಮೋಕ್ ಪರೀಕ್ಷೆಗಳಲ್ಲಿ, ಅಧಿಕೃತ ಹವಾಮಾನ ಟೂಲ್
ಇದರೊಂದಿಗೆ ಸರಿಯಾಗಿ ಉತ್ತರಿಸಿತು `qwen2.5-0.5b` SDK 2.2.1, 2.3.0, 2.3.1, 2.4.0
ಮತ್ತು 2.4.1 ಆವೃತ್ತಿಗಳಲ್ಲಿ; SDK 2.5.0 ಅದನ್ನು ನಿರಾಕರಿಸಿತು. ಪಿನ್ ಬದಲಾಯಿಸುವ ಮೊದಲು ನೇರ ಪ್ರೋಬ್ ಚಲಾಯಿಸಿ
.

### ನೇರ ಪ್ರೋಬ್

```powershell
python etc/model-preflight/foundry_local_preflight.py --alias qwen2.5-0.5b --lesson agent --live
```

ಇದರೊಂದಿಗೆ `--live` ಮತ್ತು ಕ್ಯಾಟಲಾಗ್ ಫೈಲ್‌ಗಳಿಲ್ಲದಿದ್ದಾಗ, ಅಲಿಯಾಸ್ ಮತ್ತು ರೂಪಾಂತರಗಳ ಪಟ್ಟಿಗಳು
ಸ್ಥಾಪಿಸಲಾದ SDKಯಿಂದ ಬರುತ್ತವೆ. ಎರಡೂ ಕ್ಯಾಟಲಾಗ್ ಫೈಲ್‌ಗಳಿದ್ದರೆ, ಫೈಲ್‌ಗಳೇ ಕ್ಯಾಟಲಾಗ್ ಒದಗಿಸುತ್ತವೆ ಮತ್ತು SDKಯನ್ನು
ಪ್ರೋಬ್‌ಗಾಗಿ ಮಾತ್ರ ಬಳಸಲಾಗುತ್ತದೆ. `--cache-dir` SDKಯನ್ನು ಮಾದರಿ ಕ್ಯಾಶ್‌ಗೆ ಸೂಚಿಸುತ್ತದೆ.

- ರೂಪಾಂತರವು ಈಗಾಗಲೇ ಸ್ಥಳೀಯ ಕ್ಯಾಶ್‌ನಲ್ಲಿರಬೇಕು. ಕ್ಯಾಶ್‌ನಲ್ಲಿಲ್ಲದ ರೂಪಾಂತರವನ್ನು
  ಬಿಟ್ಟುಬಿಡಲಾಗುತ್ತದೆ (NOT EXECUTED, `probe_skipped`) ಮತ್ತು ಎಂದಿಗೂ ಡೌನ್‌ಲೋಡ್ ಮಾಡುವುದಿಲ್ಲ.
- 1ರಿಂದ 40 ಪದಗಳ ಉತ್ತರ ಬಂದರೆ ಚಾಟ್ ಪಾಠ ಪಾಸಾಗುತ್ತದೆ.
- ಓದಲು-ಮಾತ್ರದ ಟೂಲ್‌ನೊಂದಿಗೆ round trip ಪಾಸಾದರೆ ಏಜೆಂಟ್ ಪಾಠ ಪಾಸಾಗುತ್ತದೆ;
  `lookup_course_topic`: ಮಾದರಿ ಟೂಲ್‌ಗೆ ಕರೆ ಮಾಡಬೇಕು, ಸರಿಯಾದ ಹೆಸರನ್ನು ಬಳಸಬೇಕು ಮತ್ತು
  ಮಾನ್ಯವಾದ ಆರ್ಗ್ಯುಮೆಂಟ್‌ಗಳನ್ನು ನೀಡಬೇಕು; ಲುಕ್ಅಪ್ ವಿಷಯವನ್ನು ಕಂಡುಹಿಡಿಯಬೇಕು, ಮತ್ತು ಅಂತಿಮ ಉತ್ತರವು
  ಫಲಿತಾಂಶವನ್ನು ಬಳಸಬೇಕು.
- ಪ್ರೋಬ್‌ನ ದೋಷ ಪಠ್ಯವನ್ನು 500 ಅಕ್ಷರಗಳಿಗೆ ಕತ್ತರಿಸಲಾಗುತ್ತದೆ. ಅದರಲ್ಲಿ ಸ್ಥಳೀಯ ಪಥಗಳು ಇರಬಹುದು, ಆದ್ದರಿಂದ
  ಅದನ್ನು ಹಂಚಿಕೊಳ್ಳುವ ಮೊದಲು ಓದಿ.
- ಮಾದರಿ ಅಥವಾ
  ಕಾರ್ಯಗತಗೊಳಿಸುವ ಪ್ರೊವೈಡರ್‌ಗಳನ್ನು ಡೌನ್‌ಲೋಡ್ ಮಾಡುವ, ಮಾದರಿಯನ್ನು ನೋಂದಾಯಿಸುವ ಅಥವಾ ವೆಬ್ ಸೇವೆಯನ್ನು ಪ್ರಾರಂಭಿಸುವ SDK ಫಂಕ್ಷನ್‌ಗಳನ್ನು ಪೂರ್ವಪರಿಶೀಲನೆ ಎಂದಿಗೂ ಕರೆಯುವುದಿಲ್ಲ. ಕೋಡ್‌ನಲ್ಲಿ ಆ ಹೆಸರುಗಳಲ್ಲಿ ಯಾವುದಾದರೂ
  ಕಂಡುಬಂದರೆ ಪರೀಕ್ಷೆ ವಿಫಲವಾಗುತ್ತದೆ.
- ನಿಜವಾದ SDKಯೊಂದಿಗೆ ನೇರ ಮಾರ್ಗವನ್ನು ಇನ್ನೂ ಚಲಾಯಿಸಿಲ್ಲ. ಈ ಫೈಲ್‌ನ ಕೊನೆಯನ್ನು ನೋಡಿ.

### ಸ್ಥಳೀಯ-ಮಾದರಿ ಜೀವನಚಕ್ರ

Foundry Local ಜೀವನಚಕ್ರ ಅಥವಾ ನಿವೃತ್ತಿ ನೀತಿ ಯಾವುದೂ ಕಂಡುಬಂದಿಲ್ಲ. ಪುಲ್ ರಿಕ್ವೆಸ್ಟ್‌ನಲ್ಲಿ ಪರಿಶೀಲಿಸಿದ ದಿನಾಂಕ ಮತ್ತು ಮೂಲಗಳೊಂದಿಗೆ
"ಸೂಚನೆ ಕಂಡುಬಂದಿಲ್ಲ" ಎಂದು ದಾಖಲಿಸಿ; ನಂತರ ಪ್ರಕಟಣೆಗೆ ಮುನ್ನ ಮತ್ತು ಪ್ರತಿ ತಿಂಗಳು
ಮತ್ತೆ ಪರಿಶೀಲಿಸಿ. ಪೂರ್ವಪರಿಶೀಲನೆಯು ಇದನ್ನು ನಿಮ್ಮ ಪರವಾಗಿ ಮಾಡಲು ಸಾಧ್ಯವಿಲ್ಲ.
ಕ್ಯಾಟಲಾಗ್‌ನಿಂದ ಅಲಿಯಾಸ್ ತೆಗೆದುಹಾಕಲ್ಪಟ್ಟಿದೆ ಎಂಬುದನ್ನು ಮಾತ್ರ ಅದು ಗಮನಿಸಬಹುದು (`alias_missing`).

ಒಂದು `phi-3` ಅಲಿಯಾಸ್ ಈ ಎಚ್ಚರಿಕೆಯನ್ನು ಸೇರಿಸುತ್ತದೆ `older_family`: ಹೊಸ
ಮಾದರಿಗಳಲ್ಲಿ ಹೊಸ ಕುಟುಂಬಕ್ಕೆ ಆದ್ಯತೆ ನೀಡಿ. ಇದು ಹೊಸತನಕ್ಕೆ ಸಂಬಂಧಿಸಿದ ಆದ್ಯತೆ; ನಿವೃತ್ತಿ ಸೂಚನೆ ಅಲ್ಲ, ಮತ್ತು ಎಚ್ಚರಿಕೆಯು
ನಿರ್ಧಾರವನ್ನು ಎಂದಿಗೂ ಬದಲಾಯಿಸುವುದಿಲ್ಲ.

## ನಿಯಮಗಳು ಮತ್ತು ಅವುಗಳ ಪರೀಕ್ಷೆಗಳು

ಪ್ರತಿ ನಿಯಮ, NOT EXECUTED ಕಾರಣ ಮತ್ತು ಎಚ್ಚರಿಕೆಗೆ ಹೆಸರಿನ ಪರೀಕ್ಷೆಯಿದೆ `test_` ಜೊತೆಗೆ ಅದರ
ಕೋಡ್. ಇದರಲ್ಲಿನ ಗಾರ್ಡ್ ಪರೀಕ್ಷೆ `tests/test_guards.py` ಈ ಪಟ್ಟಿಗಳು ಮತ್ತು
ಕೋಡ್ ಒಂದಕ್ಕೊಂದು ಹೊಂದಿಕೆಯಾಗದಿದ್ದರೆ ವಿಫಲವಾಗುತ್ತದೆ.

### ಜೀವನಚಕ್ರದ ನಿಯಮಗಳು

| ನಿಯಮ | ಪ್ರಕಾರ | ಅರ್ಥ | ಪರೀಕ್ಷೆ |
|---|---|---|---|
| `inventory_incomplete` | ಪರಿಶೀಲಿಸದ | ಮಾದರಿ ಪಥ, ಮಾದರಿ, ಸ್ಥಳ ಅಥವಾ ನಿಯೋಜನೆ ಪ್ರಕಾರ ಕಾಣೆಯಾಗಿದೆ. | `LifecycleRuleTests.test_inventory_incomplete` |
| `version_not_exact` | ಪರಿಶೀಲಿಸದ | ಆವೃತ್ತಿ ಖಾಲಿಯಾಗಿದೆ, latest, default ಅಥವಾ auto ಆಗಿದೆ; ಪರಿಶೀಲಿಸಿದ ನಿಖರ ಆವೃತ್ತಿಯಲ್ಲ. | `LifecycleRuleTests.test_version_not_exact` |
| `alias_moved_version` | ಹೊರಗಿಡಲಾಗಿದೆ | ನಿಯೋಜನೆಯು ಪರಿಶೀಲಿಸಿದ ಆವೃತ್ತಿಗಿಂತ ಬೇರೆ ಆವೃತ್ತಿಗೆ ಹೊಂದಿಕೆಯಾಗುತ್ತದೆ. | `LifecycleRuleTests.test_alias_moved_version` |
| `upgrade_policy_not_pinned` | ಹೊರಗಿಡಲಾಗಿದೆ | ಅಪ್‌ಗ್ರೇಡ್ ನೀತಿಯು ನಿಯೋಜನೆಯನ್ನು ಮತ್ತೊಂದು ಆವೃತ್ತಿಗೆ ಬದಲಾಯಿಸಬಹುದು. | `LifecycleRuleTests.test_upgrade_policy_not_pinned` |
| `upgrade_policy_missing` | ಪರಿಶೀಲಿಸದ | ಯಾವುದೇ ಅಪ್‌ಗ್ರೇಡ್ ನೀತಿ ದಾಖಲಿಸಿಲ್ಲ. | `LifecycleRuleTests.test_upgrade_policy_missing` |
| `no_lifecycle_record` | ಪರಿಶೀಲಿಸದ | ಮಾದರಿ ಮತ್ತು ಆವೃತ್ತಿಗೆ ಯಾವುದೇ ಜೀವನಚಕ್ರ ದಾಖಲೆ ಇಲ್ಲ. | `LifecycleRuleTests.test_no_lifecycle_record` |
| `wrong_region` | ಪರಿಶೀಲಿಸದ | ದಾಖಲೆಗಳು ಬೇರೆ ಸ್ಥಳಕ್ಕೆ ಸಂಬಂಧಿಸಿದ್ದರಿಂದ, ಈ ಸ್ಥಳಕ್ಕೆ ಯಾವುದೇ ಪುರಾವೆಯಿಲ್ಲ. | `LifecycleRuleTests.test_wrong_region` |
| `wrong_deployment_type` | ಪರಿಶೀಲಿಸದ | ದಾಖಲೆಗಳು ಬೇರೆ ನಿಯೋಜನೆ ಪ್ರಕಾರಕ್ಕೆ ಸಂಬಂಧಿಸಿದ್ದರಿಂದ, ಇದಕ್ಕೆ ಯಾವುದೇ ಪುರಾವೆಯಿಲ್ಲ. | `LifecycleRuleTests.test_wrong_deployment_type` |
| `contradictory_records` | ಪರಿಶೀಲಿಸದ | ಒಂದೇ tuple ಗಾಗಿ ಇರುವ ಎರಡು ದಾಖಲೆಗಳಲ್ಲಿ ಹಂತ ಅಥವಾ ದಿನಾಂಕಗಳು ಹೊಂದಿಕೆಯಾಗುವುದಿಲ್ಲ. | `LifecycleRuleTests.test_contradictory_records` |
| `stage_preview` | ಹೊರಗಿಡಲಾಗಿದೆ | ಹಂತವು ಪೂರ್ವವೀಕ್ಷಣೆಯಲ್ಲಿದೆ. | `LifecycleRuleTests.test_stage_preview` |
| `stage_legacy` | ಹೊರಗಿಡಲಾಗಿದೆ | ಹಂತವು ಪರಂಪರೆಯಲ್ಲಿದೆ. | `LifecycleRuleTests.test_stage_legacy` |
| `stage_not_ga` | ಹೊರಗಿಡಲಾಗಿದೆ | ಹಂತವು ಹಂತ ಹಂತವಾಗಿ ಸ್ಥಗಿತಗೊಳ್ಳುತ್ತಿದೆ, ಸ್ಥಗಿತಗೊಂಡಿದೆ ಅಥವಾ ನಿವೃತ್ತವಾಗಿದೆ. | `LifecycleRuleTests.test_stage_not_ga` |
| `stage_unrecognised` | ಪರಿಶೀಲಿಸದ | ಹಂತವು ಸಾಮಾನ್ಯ ಲಭ್ಯತೆಯಲ್ಲಿಲ್ಲ ಮತ್ತು ಪೂರ್ವಪರಿಶೀಲನೆಗೆ ತಿಳಿದಿರುವ ಹಂತಗಳಲ್ಲಿ ಒಂದೂ ಅಲ್ಲ (ಉದಾಹರಣೆಗೆ Stable). | `LifecycleRuleTests.test_stage_unrecognised` |
| `unknown_deprecation_date` | ಪರಿಶೀಲಿಸದ | ಸ್ಥಗಿತಗೊಳಿಸುವ ದಿನಾಂಕ ಕಾಣೆಯಾಗಿದೆ ಅಥವಾ ಅದು ದಿನಾಂಕವಲ್ಲ. | `LifecycleRuleTests.test_unknown_deprecation_date` |
| `unknown_retirement_date` | ಪರಿಶೀಲಿಸದ | ನಿವೃತ್ತಿ ದಿನಾಂಕ ಕಾಣೆಯಾಗಿದೆ ಅಥವಾ ಅದು ದಿನಾಂಕವಲ್ಲ. | `LifecycleRuleTests.test_unknown_retirement_date` |
| `deprecation_not_after_cutoff` | ಹೊರಗಿಡಲಾಗಿದೆ | ಸ್ಥಗಿತಗೊಳಿಸುವ ದಿನಾಂಕವು ಕಟ್‌ಆಫ್ ದಿನಾಂಕದಂದು ಅಥವಾ ಅದಕ್ಕಿಂತ ಮುಂಚೆ ಇದೆ (ದಿನಾಂಕವು ಕನಿಷ್ಠ ಮಿತಿಯಾಗಿದ್ದರೆ ಪರಿಶೀಲಿಸದ). | `LifecycleRuleTests.test_deprecation_not_after_cutoff` |
| `retirement_not_after_cutoff` | ಹೊರಗಿಡಲಾಗಿದೆ | ನಿವೃತ್ತಿ ದಿನಾಂಕವು ಕಟ್‌ಆಫ್ ದಿನಾಂಕದಂದು ಅಥವಾ ಅದಕ್ಕಿಂತ ಮುಂಚೆ ಇದೆ (ದಿನಾಂಕವು ಕನಿಷ್ಠ ಮಿತಿಯಾಗಿದ್ದರೆ ಪರಿಶೀಲಿಸದ). | `LifecycleRuleTests.test_retirement_not_after_cutoff` |
| `lower_bound_not_applicable` | ಪರಿಶೀಲಿಸದ | ಕನಿಷ್ಠ ಮಿತಿಯು ಸಾರ್ವಜನಿಕ ಕ್ಲೌಡ್‌ಗೆ ಮತ್ತು ಸೂಕ್ಷ್ಮ-ಟ್ಯೂನ್ ಮಾಡದ ಮಾದರಿಗೆ ಮಾತ್ರ ಮಾನ್ಯ. | `LifecycleRuleTests.test_lower_bound_not_applicable` |
| `milestone_evidence_missing` | ಪರಿಶೀಲಿಸದ | ಒಂದು ಮೈಲಿಗಲ್ಲಿನ ದಿನಾಂಕ ಎಲ್ಲಿಂದ ಬಂದಿದೆ ಎಂದು ತಿಳಿಸುವ ಪುರಾವೆ ಪಠ್ಯವಿಲ್ಲ. | `LifecycleRuleTests.test_milestone_evidence_missing` |
| `sources_missing` | ಪರಿಶೀಲಿಸದ | ದಾಖಲೆಯಲ್ಲಿ ಯಾವುದೇ ಮೂಲವನ್ನು ಪಟ್ಟಿ ಮಾಡಿಲ್ಲ. | `LifecycleRuleTests.test_sources_missing` |
| `check_date_invalid` | ಪರಿಶೀಲಿಸದ | UTC ಪರಿಶೀಲನಾ ದಿನಾಂಕ ಕಾಣೆಯಾಗಿದೆ, ಅದು ದಿನಾಂಕವಲ್ಲ ಅಥವಾ ಉಲ್ಲೇಖ ದಿನಾಂಕಕ್ಕಿಂತ ನಂತರದಾಗಿದೆ. | `LifecycleRuleTests.test_check_date_invalid` |
| `check_date_stale` | ಪರಿಶೀಲಿಸದ | ಉಲ್ಲೇಖ ದಿನಾಂಕಕ್ಕಿಂತ ಪರಿಶೀಲನೆ ಒಂದು ಕ್ಯಾಲೆಂಡರ್ ತಿಂಗಳಿಗಿಂತ ಹೆಚ್ಚು ಹಳೆಯದು. | `LifecycleRuleTests.test_check_date_stale` |
| `ineligible_dependency` | ಅವಲಂಬನೆ | ಮರೆಮಾಡಿದ ಅವಲಂಬನೆ (ಗ್ರೇಡರ್, ಟೂಲ್ ಮಾದರಿ, ಏಜೆಂಟ್ ವ್ಯಾಖ್ಯಾನ, ರೌಟರ್) ಅದೇ ನಿಯಮಗಳಲ್ಲಿ ವಿಫಲವಾಗಿದೆ. | `LifecycleRuleTests.test_ineligible_dependency` |

### ಜೀವನಚಕ್ರ: NOT EXECUTED

| ಕಾರಣ | ಪ್ರಕಾರ | ಅರ್ಥ | ಪರೀಕ್ಷೆ |
|---|---|---|---|
| `no_inventory` | ಕಾರ್ಯಗತಗೊಳಿಸಿಲ್ಲ | ಇನ್‌ವೆಂಟರಿಯಲ್ಲಿ ವಿತರಿಸಲಾದ ಮಾದರಿ ಯಾವುದೂ ಪಟ್ಟಿ ಮಾಡಿಲ್ಲ; ಆದ್ದರಿಂದ ಯಾವುದನ್ನೂ ಪರಿಶೀಲಿಸಲಾಗಿಲ್ಲ. | `LifecycleNotExecutedTests.test_no_inventory` |
| `no_lifecycle_data` | ಕಾರ್ಯಗತಗೊಳಿಸಿಲ್ಲ | ಜೀವನಚಕ್ರ ದಾಖಲೆಗಳಿಲ್ಲ; ಆದ್ದರಿಂದ ಯಾವುದಕ್ಕೂ ಪುರಾವೆ ಒದಗಿಸಲಾಗುವುದಿಲ್ಲ. | `LifecycleNotExecutedTests.test_no_lifecycle_data` |
| `not_authenticated` | ಕಾರ್ಯಗತಗೊಳಿಸಿಲ್ಲ | ಸೈನ್ ಇನ್ ಮಾಡದೆ ಜೀವನಚಕ್ರದ ಡೇಟಾವನ್ನು ರಫ್ತು ಮಾಡಲಾಗಿದೆ; ಇದು ಪುರಾವೆಯಲ್ಲ. | `LifecycleNotExecutedTests.test_not_authenticated` |
| `data_unreadable` | ಕಾರ್ಯಗತಗೊಳಿಸಿಲ್ಲ | ಡೇಟಾ ಫೈಲ್ ಕಾಣೆಯಾಗಿದೆ, UTF-8 JSON ಅಲ್ಲ ಅಥವಾ ತಪ್ಪಾದ ರಚನೆಯಲ್ಲಿದೆ. | `LifecycleNotExecutedTests.test_data_unreadable` |

### Foundry Local ನಿಯಮಗಳು

| ನಿಯಮ | ಪ್ರಕಾರ | ಅರ್ಥ | ಪರೀಕ್ಷೆ |
|---|---|---|---|
| `python_version_unsupported` | ತಿರಸ್ಕರಿಸಲಾಗಿದೆ | Python 3.11ರಿಂದ 3.14ರವರೆಗಿನ, ಪಿನ್ ಮಾಡಿದ SDKಯ ವ್ಯಾಪ್ತಿಯ ಹೊರಗಿದೆ. | `FoundryLocalRuleTests.test_python_version_unsupported` |
| `sdk_outside_pin` | ತಿರಸ್ಕರಿಸಲಾಗಿದೆ | ಸ್ಥಾಪಿಸಲಾದ foundry-local-sdk ನಿಖರವಾಗಿ ಪಿನ್ ಮಾಡಿದ ಬಿಡುಗಡೆಯಲ್ಲ. | `FoundryLocalRuleTests.test_sdk_outside_pin` |
| `alias_missing` | ತಿರಸ್ಕರಿಸಲಾಗಿದೆ | ಅಲಿಯಾಸ್ ಕ್ಯಾಟಲಾಗ್‌ನಲ್ಲಿಲ್ಲ. ಬೇರೆ ಯಾವುದೇ ಮಾದರಿಯನ್ನು ಬದಲಿಯಾಗಿ ಬಳಸುವುದಿಲ್ಲ. | `FoundryLocalRuleTests.test_alias_missing` |
| `source_not_public` | ತಿರಸ್ಕರಿಸಲಾಗಿದೆ | ಅಲಿಯಾಸ್ ದಾಖಲೆ ಅಥವಾ ಅದರ CPU ರೂಪಾಂತರ Public ಮೂಲದಿಂದ ಬಂದಿಲ್ಲ. | `FoundryLocalRuleTests.test_source_not_public` |
| `license_not_allowed` | ತಿರಸ್ಕರಿಸಲಾಗಿದೆ | ಪರವಾನಗಿ ಕಾಣೆಯಾಗಿದೆ ಅಥವಾ apache-2.0 ಅಥವಾ MIT ಅಲ್ಲ. | `FoundryLocalRuleTests.test_license_not_allowed` |
| `no_cpu_variant` | ತಿರಸ್ಕರಿಸಲಾಗಿದೆ | ಅಲಿಯಾಸ್‌ಗೆ CPU ರೂಪಾಂತರವಿಲ್ಲ. | `FoundryLocalRuleTests.test_no_cpu_variant` |
| `download_size_unknown` | ತಿರಸ್ಕರಿಸಲಾಗಿದೆ | CPU ರೂಪಾಂತರವು ಡೌನ್‌ಲೋಡ್ ಗಾತ್ರವನ್ನು ಪಟ್ಟಿ ಮಾಡಿಲ್ಲ. | `FoundryLocalRuleTests.test_download_size_unknown` |
| `tool_flag_false` | ತಿರಸ್ಕರಿಸಲಾಗಿದೆ | ಏಜೆಂಟ್ ಪಾಠಕ್ಕೆ ಟೂಲ್ ಕರೆ ಮಾಡುವಿಕೆ ಅಗತ್ಯವಿದೆ ಮತ್ತು ಕ್ಯಾಟಲಾಗ್ ಫ್ಲ್ಯಾಗ್ false ಆಗಿದೆ. | `FoundryLocalRuleTests.test_tool_flag_false` |
| `tool_flag_not_reported` | ತಿರಸ್ಕರಿಸಲಾಗಿದೆ | ಏಜೆಂಟ್ ಪಾಠಕ್ಕೆ ಟೂಲ್ ಕರೆ ಮಾಡುವಿಕೆ ಅಗತ್ಯವಿದೆ ಮತ್ತು ಕ್ಯಾಟಲಾಗ್‌ನಲ್ಲಿ ಫ್ಲ್ಯಾಗ್ ಇಲ್ಲ. | `FoundryLocalRuleTests.test_tool_flag_not_reported` |
| `probe_failed` | ತಿರಸ್ಕರಿಸಲಾಗಿದೆ | ಪರೀಕ್ಷಾ ಪರಿಶೀಲನೆ ನಡೆಸಲಾಯಿತು ಮತ್ತು ಫ್ಲ್ಯಾಗ್ ಏನೇ ಹೇಳಿದರೂ ಮಾದರಿ ಅದರಲ್ಲಿ ಉತ್ತೀರ್ಣವಾಗಲಿಲ್ಲ. | `FoundryLocalRuleTests.test_probe_failed` |

### Foundry Local: ಕಾರ್ಯಗತಗೊಳಿಸಲಾಗಿಲ್ಲ

| ಕಾರಣ | ಪ್ರಕಾರ | ಇದರ ಅರ್ಥ | ಪರೀಕ್ಷೆ |
|---|---|---|---|
| `sdk_not_installed` | ಕಾರ್ಯಗತಗೊಳಿಸಲಾಗಿಲ್ಲ | foundry-local-sdk ಇನ್‌ಸ್ಟಾಲ್ ಆಗಿಲ್ಲ, ಆದ್ದರಿಂದ ಇಲ್ಲಿ Foundry Local ಇಲ್ಲ. | `FoundryLocalNotExecutedTests.test_sdk_not_installed` |
| `no_catalog_data` | ಕಾರ್ಯಗತಗೊಳಿಸಲಾಗಿಲ್ಲ | ಕ್ಯಾಟಲಾಗ್ ಡೇಟಾ ನೀಡಲಾಗಿಲ್ಲ. ಎರಡೂ ಕ್ಯಾಟಲಾಗ್ ಫೈಲ್‌ಗಳನ್ನು ನೀಡಿ ಅಥವಾ --live ಬಳಸಿ. | `FoundryLocalNotExecutedTests.test_no_catalog_data` |
| `catalog_unreadable` | ಕಾರ್ಯಗತಗೊಳಿಸಲಾಗಿಲ್ಲ | ಕ್ಯಾಟಲಾಗ್ ಫೈಲ್ ಇಲ್ಲ, UTF-8 JSON ಅಲ್ಲ ಅಥವಾ ತಪ್ಪಾದ ರಚನೆಯಲ್ಲಿದೆ. | `FoundryLocalNotExecutedTests.test_catalog_unreadable` |
| `probe_not_run` | ಕಾರ್ಯಗತಗೊಳಿಸಲಾಗಿಲ್ಲ | ಲೈವ್ ಪರಿಶೀಲನೆಗೆ ವಿನಂತಿಸಲಾಗಿಲ್ಲ. ರೂಪಾಂತರವನ್ನು ಕ್ಯಾಶ್‌ನಲ್ಲಿ ಇಟ್ಟುಕೊಂಡು --live ಬಳಸಿ. | `FoundryLocalNotExecutedTests.test_probe_not_run` |
| `probe_skipped` | ಕಾರ್ಯಗತಗೊಳಿಸಲಾಗಿಲ್ಲ | ರೂಪಾಂತರವು ಸ್ಥಳೀಯ ಮಾದರಿ ಕ್ಯಾಶ್‌ನಲ್ಲಿ ಇಲ್ಲ; ಈ ಪೂರ್ವಪರಿಶೀಲನೆಯು ಎಂದಿಗೂ ಡೌನ್‌ಲೋಡ್ ಮಾಡುವುದಿಲ್ಲ. | `FoundryLocalNotExecutedTests.test_probe_skipped` |
| `live_unavailable` | ಕಾರ್ಯಗತಗೊಳಿಸಲಾಗಿಲ್ಲ | ಲೈವ್ ರನ್‌ಟೈಮ್ ತೆರೆಯಲು ಸಾಧ್ಯವಾಗಲಿಲ್ಲ. | `FoundryLocalNotExecutedTests.test_live_unavailable` |

### Foundry Local: ಎಚ್ಚರಿಕೆಗಳು

| ಎಚ್ಚರಿಕೆ | ಪ್ರಕಾರ | ಇದರ ಅರ್ಥ | ಪರೀಕ್ಷೆ |
|---|---|---|---|
| `older_family` | ಎಚ್ಚರಿಕೆ | phi-3 ಕುಟುಂಬವು ಹಳೆಯದು; ಹೊಸ ಮಾದರಿಗಳಲ್ಲಿ ಹೊಸತಾದ ಕುಟುಂಬಕ್ಕೆ ಆದ್ಯತೆ ನೀಡಬೇಕು. | `FoundryLocalWarningTests.test_older_family` |
| `live_cleanup_failed` | ಎಚ್ಚರಿಕೆ | ಪರಿಶೀಲನೆ ಪೂರ್ಣಗೊಂಡಿತು, ಆದರೆ SDK ಮುಚ್ಚುವಿಕೆ ವಿಫಲವಾಯಿತು. | `FoundryLocalWarningTests.test_live_cleanup_failed` |

## ಇತರ ಪ್ರಕರಣಗಳು ಮತ್ತು ಅವುಗಳ ಪರೀಕ್ಷೆಗಳು

| ಪ್ರಕರಣ | ಪರೀಕ್ಷೆ |
|---|---|
| ಎರಡೂ ಮೈಲಿಗಲ್ಲುಗಳು ನಂತರದ ದಿನಾಂಕಗಳಾಗಿರುವ, ಪುರಾವೆಯುಳ್ಳ ಅರ್ಹ ಟ್ಯೂಪಲ್ ಅನ್ನು ಸ್ವೀಕರಿಸಲಾಗುತ್ತದೆ | `LifecycleFixtureTests.test_the_eligible_inventory_is_accepted` |
| ಕಟ್‌ಆಫ್ ದಿನಾಂಕದ ಮೇಲಿರುವ ಮೈಲಿಗಲ್ಲನ್ನು ತಿರಸ್ಕರಿಸಲಾಗುತ್ತದೆ | `LifecycleBoundaryTests.test_a_milestone_must_be_strictly_after_the_cutoff` |
| ಕಟ್‌ಆಫ್ ನಂತರದ ಒಂದು ದಿನದ ಕನಿಷ್ಠ ಮಿತಿಯನ್ನು ಸ್ವೀಕರಿಸಲಾಗುತ್ತದೆ | `LifecycleBoundaryTests.test_a_lower_bound_one_day_after_the_cutoff_is_accepted` |
| ವಿಂಡೋ ಒಳಗೆ ಇರುವ ಯಾವುದೇ ಒಂದು ಮೈಲಿಗಲ್ಲು ಮಾದರಿಯನ್ನು ತಿರಸ್ಕರಿಸುತ್ತದೆ | `LifecycleBoundaryTests.test_either_milestone_inside_the_window_rejects_the_sample` |
| ಕಟ್‌ಆಫ್ ತಿಂಗಳ ಕೊನೆಯ ದಿನಕ್ಕೆ ಸೀಮಿತಗೊಳ್ಳುತ್ತದೆ | `LifecycleBoundaryTests.test_the_cutoff_clamps_to_the_month_end` |
| `gpt-5.2` ಆವೃತ್ತಿ 2025-12-11 ನಿವೃತ್ತಿ 2027-06-08 | `LifecycleFixtureTests.test_gpt_5_2_version_2025_12_11_retiring_2027_06_08_is_rejected` |
| `gpt-4o-mini` ಆವೃತ್ತಿ 2024-07-18 | `LifecycleFixtureTests.test_gpt_4o_mini_version_2024_07_18_is_rejected` |
| ಅಡಿಟಿಪ್ಪಣಿಯಲ್ಲಿ ಮಾತ್ರ ತೋರಿಸುವ ಅಸಮ್ಮತಿ ಸೂಚನೆ | `LifecycleFixtureTests.test_a_footnoted_deprecation_inside_the_window_is_rejected` |
| ಪ್ರತಿಯೊಂದು ತಿರಸ್ಕರಣಾ ಫಿಕ್ಚರ್ ತನ್ನದೇ ನಿಯಮವನ್ನು ಸಕ್ರಿಯಗೊಳಿಸುತ್ತದೆ | `LifecycleFixtureTests.test_each_rejection_fixture_trips_its_rule` |
| ಈಗಾಗಲೇ ಅಸಮ್ಮತಿಗೊಂಡಿರುವ ಗ್ರೇಡರ್ ಮಾದರಿಯನ್ನು ತಿರಸ್ಕರಿಸುತ್ತದೆ | `LifecycleFixtureTests.test_the_ineligible_grader_is_a_model_that_is_already_deprecated` |
| ದೃಢೀಕರಣವಿಲ್ಲದ ರಫ್ತು ಕಾರ್ಯಗತಗೊಳಿಸಲಾಗಿಲ್ಲ | `LifecycleNotExecutedTests.test_an_unauthenticated_export_has_no_records_and_is_not_executed` |
| ಪ್ರತಿ ಜೀವನಚಕ್ರ ಫಲಿತಾಂಶವು ಶೂನ್ಯ ನೆಟ್‌ವರ್ಕ್ ಕರೆಗಳನ್ನು ವರದಿ ಮಾಡುತ್ತದೆ | `LifecycleOutputTests.test_every_outcome_reports_zero_network_calls` |
| ಚಾಟ್ ಪಾಠವನ್ನು ಉತ್ತೀರ್ಣವಾದ ಪರಿಶೀಲನೆಯ ನಂತರ ಮಾತ್ರ ಸ್ವೀಕರಿಸಲಾಗುತ್ತದೆ | `FoundryLocalDecisionTests.test_a_chat_lesson_is_accepted_only_after_a_passing_probe` |
| ಏಜೆಂಟ್ ಪಾಠವನ್ನು ಉತ್ತೀರ್ಣವಾದ ಟೂಲ್ ರೌಂಡ್ ಟ್ರಿಪ್‌ನ ನಂತರ ಮಾತ್ರ ಸ್ವೀಕರಿಸಲಾಗುತ್ತದೆ | `FoundryLocalDecisionTests.test_an_agent_lesson_is_accepted_only_after_a_passing_tool_round_trip` |
| Foundry Local ಇಲ್ಲದ ಯಂತ್ರದಲ್ಲಿ ಕಾರ್ಯಗತಗೊಳಿಸಲಾಗುವುದಿಲ್ಲ ಮತ್ತು ಯಾವುದನ್ನೂ ತೆರೆಯಲಾಗುವುದಿಲ್ಲ | `FoundryLocalCommandLineTests.test_a_machine_without_foundry_local_is_not_executed_and_nothing_is_opened` |
| ಲೈವ್ ರನ್ ಕ್ಯಾಶ್‌ನಲ್ಲಿಲ್ಲದ ರೂಪಾಂತರವನ್ನು ಹಾಗೆಯೇ ಬಿಡುತ್ತದೆ | `FoundryLocalCommandLineTests.test_a_live_run_leaves_an_uncached_variant_alone` |

## ಫಿಕ್ಚರ್‌ಗಳು

ಎಲ್ಲ ಫಿಕ್ಚರ್‌ಗಳು ಒಂದು ಆಫ್‌ಲೈನ್ JSON `description`. ಯಾವುದರಲ್ಲಿಯೂ ಟೆನಂಟ್,
ಚಂದಾದಾರಿಕೆ, ನಿಯೋಜನೆಯ ಹೆಸರು, ಕೀ ಅಥವಾ ಎಂಡ್‌ಪಾಯಿಂಟ್ ಇರುವುದಿಲ್ಲ.

| ಫಿಕ್ಚರ್ | ವಿಷಯ |
|---|---|
| `lifecycle/records.json` | ಜೀವನಚಕ್ರ ದಾಖಲೆಗಳು. ಈ `gpt-5.2`, `gpt-4o-mini` ಮತ್ತು `mistral-document-ai-2512` ದಾಖಲೆಗಳು 2026-12-11 ರಂದು ಪ್ರಾದೇಶಿಕ ಮಾದರಿ ಪಟ್ಟಿ ಮತ್ತು ನಿವೃತ್ತಿ ವೇಳಾಪಟ್ಟಿಯಿಂದ ಓದಿದ ಮೌಲ್ಯಗಳನ್ನು ಹೊಂದಿವೆ (ಆ `gpt-5.2` ಅಸಮ್ಮತಿ ಸೂಚನೆಯು ಕನಿಷ್ಠ ಮಿತಿಯಾಗಿದೆ). ಪ್ರತಿಯೊಂದು `example-*` ದಾಖಲೆಯೂ ಕೃತಕವಾಗಿದೆ. |
| `lifecycle/records_unauthenticated.json` | ಸೈನ್ ಇನ್ ಮಾಡದೆ ಪ್ರಯತ್ನಿಸಿದ ರಫ್ತು. |
| `lifecycle/inventory_eligible.json` | 2026-12-11 ರಂದು ಸ್ವೀಕರಿಸಲಾದ ಕೃತಕ ಮಾದರಿಗಳು. |
| `lifecycle/inventory_regression.json` | ಮೂರು ರಿಗ್ರೆಶನ್ ಮಾದರಿಗಳು; ಇವೆಲ್ಲವನ್ನೂ 2026-12-11 ರಂದು ತಿರಸ್ಕರಿಸಲಾಗಿದೆ. |
| `lifecycle/inventory_rejections.json` | ಪ್ರತಿಯೊಂದೂ ಒಂದೊಂದು ನಿಯಮವನ್ನು ಸಕ್ರಿಯಗೊಳಿಸುವ ಕೃತಕ ಮಾದರಿಗಳು. |
| `lifecycle/inventory_empty.json` | ಮಾದರಿಗಳಿಲ್ಲ: ಕಾರ್ಯಗತಗೊಳಿಸಲಾಗಿಲ್ಲ. |
| `foundry_local/aliases.json` | ಇದರ ರಚನೆ `foundry model list -o json`: ಒಂಬತ್ತು ದಾಖಲೆಗಳನ್ನು ನೈಜ ರಫ್ತಿನಿಂದ ನಕಲಿಸಲಾಗಿದೆ ಮತ್ತು ಮೂರು ಕೃತಕ `example-*` ದಾಖಲೆಗಳು ಮೂಲ, ಪರವಾನಗಿ ಮತ್ತು ಗಾತ್ರ ನಿಯಮಗಳಿಗಾಗಿ ಇವೆ. |
| `foundry_local/variants.json` | ಇದರ ರಚನೆ `foundry model list --variants -o json`, ನೈಜ ಮತ್ತು ಕೃತಕ ದಾಖಲೆಗಳ ಅದೇ ವಿಭಜನೆಯೊಂದಿಗೆ. |
| `foundry_local/environments.json` | Python 3.15 ಮತ್ತು 2.5.0 ಹಾಗೂ 1.2.4 SDKಗಳನ್ನು ಒಳಗೊಂಡ ಹೆಸರಿಸಲಾದ Python ಮತ್ತು SDK ಸಂಯೋಜನೆಗಳು. ಇವು ವಿವರಣೆಗಳು, ನೈಜ ಇಂಟರ್‌ಪ್ರಿಟರ್‌ಗಳಲ್ಲ. |
| `foundry_local/probe_results.json` | ಪರೀಕ್ಷಾ ಡಬಲ್‌ಗಳಾಗಿ ಬಳಸಿದ ಪರಿಶೀಲನಾ ಫಲಿತಾಂಶಗಳು. ಎರಡು ವೈಫಲ್ಯಗಳು SDK 2.5.0 ರಿಂದ ದಾಖಲಿಸಲ್ಪಟ್ಟಿವೆ; ಉತ್ತೀರ್ಣ ಮತ್ತು ಕ್ಯಾಶ್‌ನಲ್ಲಿಲ್ಲದ ಮಾದರಿಗಳನ್ನು ನಿರ್ಮಿಸಲಾಗಿದೆ. |

ಇನ್‌ವೆಂಟರಿಗಳಲ್ಲಿರುವ ಮಾರ್ಗಗಳು ಕೇವಲ ಪ್ಲೇಸ್‌ಹೋಲ್ಡರ್‌ಗಳು, ಈ ರೆಪೊಸಿಟರಿಯಲ್ಲಿರುವ ಫೈಲ್‌ಗಳಲ್ಲ.
ನೈಜ ದಾಖಲೆಗಳಲ್ಲಿನ ದಿನಾಂಕಗಳನ್ನು 2026-12-11 ರಂದು ಓದಲಾಗಿದೆ; ಅವು ಹಳೆಯದಾಗುತ್ತವೆ: ಅವುಗಳನ್ನು
ಮೂಲಗಳಿಂದ ನವೀಕರಿಸಿ; ಹೊಸ ನಿರ್ಧಾರಕ್ಕಾಗಿ ಅವುಗಳನ್ನು ಅವಲಂಬಿಸುವ ಮೊದಲು ಹೀಗೆ ಮಾಡಿ.

## ಪರಿಶೀಲಿಸದಿರುವುದು

- ನೈಜ SDK ವಿರುದ್ಧ ಲೈವ್ Foundry Local ಪರಿಶೀಲನೆಯನ್ನು ನಡೆಸಲಾಗಿಲ್ಲ. ಪರೀಕ್ಷೆಗಳು
  ಅದನ್ನು ನಕಲಿ SDK ಮೂಲಕ ಮಾತ್ರ ಪರೀಕ್ಷಿಸುತ್ತವೆ (`tests/_fake_sdk.py`).
- SDK ಅನ್ನು ಪ್ರಾರಂಭಿಸುವುದರಿಂದ ಅಥವಾ ಅದರ ಕ್ಯಾಟಲಾಗ್ ಅನ್ನು ಪಟ್ಟಿ ಮಾಡುವುದರಿಂದ
  ನೆಟ್‌ವರ್ಕ್ ವಿನಂತಿಗಳು ಉಂಟಾಗುತ್ತವೆಯೇ ಎಂಬುದನ್ನು ಪರಿಶೀಲಿಸಲಾಗಿಲ್ಲ. ಇದನ್ನು `--live` ನೆಟ್‌ವರ್ಕ್ ಬಳಸುವ ಸಾಧ್ಯತೆಯಿದೆ ಎಂದು ಪರಿಗಣಿಸಿ.
- SDK ಕ್ಯಾಟಲಾಗ್ ಹೇಗೆ ಇದಕ್ಕೆ ಹೊಂದಿಕೊಳ್ಳುತ್ತದೆ ಎಂಬುದು `Public` ಮೂಲವನ್ನು ಪರಿಶೀಲಿಸಲಾಗಿಲ್ಲ. ಒಂದು
  ದಾಖಲಾದ ರನ್‌ನಲ್ಲಿ, CLI 53 ಅನ್ನು ಪಟ್ಟಿ ಮಾಡಿದಾಗ SDK 52 ಅಲಿಯಾಸ್‌ಗಳನ್ನು ಪಟ್ಟಿ ಮಾಡಿತು; ಆದರೆ
  `deepseek-r1-1.5b`ಇಲ್ಲ. ಲೈವ್ ಕ್ಯಾಟಲಾಗ್ ಆ ಅಲಿಯಾಸ್ ಅನ್ನು `alias_missing` ಎಂದು ಮತ್ತು
  CLI ರಫ್ತು ಅದನ್ನು `no_cpu_variant`ಎಂದು ವರದಿ ಮಾಡುತ್ತದೆ. ಎರಡೂ ತಿರಸ್ಕರಿಸುತ್ತವೆ.
- ಇವುಗಳ ಔಟ್‌ಪುಟ್ ರಚನೆಗಳನ್ನು `az cognitiveservices model list` ಮತ್ತು ನಿಯೋಜನೆಗಳನ್ನು ಪಟ್ಟಿ ಮಾಡುವ ಆಜ್ಞೆಯ ಔಟ್‌ಪುಟ್ ರಚನೆಯನ್ನು
  ಪರಿಶೀಲಿಸಲಾಗಿಲ್ಲ.
- ದಾಖಲಿಸಲಾದ ವೈಫಲ್ಯಗಳು ಪಿನ್ ಮಾಡಲಾದ 2.4.1 ಅಲ್ಲ, SDK 2.5.0 ಅನ್ನು ಬಳಸುತ್ತವೆ. ಈ
  `lookup_course_topic` ಪರಿಶೀಲನೆಯನ್ನು 2.4.1 ನಲ್ಲಿ ನಡೆಸಲಾಗಿಲ್ಲ.
- ಪ್ರತಿ ಅಲಿಯಾಸ್‌ಗೆ ಒಂದು CPU ರೂಪಾಂತರವಿದೆ ಎಂದು ಊಹಿಸಲಾಗಿದೆ: ಪಟ್ಟಿಯಲ್ಲಿರುವ ಮೊದಲನೆಯದು.
- ಆಫ್‌ಸೆಟ್ ಇಲ್ಲದ ದಿನಾಂಕ ಮತ್ತು ಸಮಯವನ್ನು UTC ಎಂದು ಓದಲಾಗುತ್ತದೆ.
- ಗಾರ್ಡ್ ಪರೀಕ್ಷೆಗಳು ಎಚ್ಚರಿಕೆ ಸೂಚಕಗಳು ಮಾತ್ರ, ಪುರಾವೆಗಳಲ್ಲ. ಅವು ಇಂಪೋರ್ಟ್‌ಗಳು ಮತ್ತು ಹೆಸರುಗಳನ್ನು ಪರಿಶೀಲಿಸುತ್ತವೆ;
  ಯಾವುದೇ ಕೋಡ್ ಮಾರ್ಗವೂ ನೆಟ್‌ವರ್ಕ್ ತಲುಪುವುದಿಲ್ಲ ಎಂದು ತೋರಿಸಲಾರವು.
- ಪರೀಕ್ಷೆಗಳನ್ನು Windows ನಲ್ಲಿ ಮಾತ್ರ, Python 3.10 ರಿಂದ 3.15.2 ವರೆಗೆ ನಡೆಸಲಾಗಿದೆ. Python 3.15
  ರಲ್ಲಿನ Foundry Local ಪೂರ್ವಪರಿಶೀಲನಾ ಪ್ರಕರಣವನ್ನು ವಿವರಿಸಲಾದ ಪರಿಸರದೊಂದಿಗೆ ಪರಿಶೀಲಿಸಲಾಗಿದೆ,
  ನೈಜ 3.15 ಇಂಟರ್‌ಪ್ರಿಟರ್‌ನಲ್ಲಿನ SDK ಮೂಲಕವಲ್ಲ; ಏಕೆಂದರೆ ಪಿನ್ ಮಾಡಲಾದ SDK
  3.15 ಅನ್ನು ಬೆಂಬಲಿಸುವುದಿಲ್ಲ.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**ಅಸ್ವೀಕಾರ**:
ಈ ದಸ್ತಾವೇಜು AI ಅನುವಾದ ಸೇವೆ [Co-op Translator](https://github.com/Azure/co-op-translator) ಬಳಸಿ ಅನುವಾದಿಸಲಾಗಿದೆ. ನಾವು ನಿಖರತೆಯನ್ನು ಸಾಧಿಸಲು ಪ್ರಯತ್ನಿಸುತ್ತಿದ್ದರೂ, ದಯವಿಟ್ಟು ಗಮನಿಸಿ, ಸ್ವಯಂಚಾಲಿತ ಅನುವಾದಗಳಲ್ಲಿ ದೋಷಗಳು ಅಥವಾ ಅಸಡ್ಡೆಗಳು ಇರಬಹುದು. ಮೂಲ ಭಾಷೆಯಲ್ಲಿರುವ ಮೂಲ ದಸ್ತಾವೇಜು ಪ್ರಾಮಾಣಿಕ ಮೂಲವೆಂದು ಪರಿಗಣಿಸಬೇಕು. ಪ್ರಮುಖ ಮಾಹಿತಿಗಾಗಿ, ವೃತ್ತಿಪರ ಮಾನವ ಅನುವಾದವನ್ನು ಶಿಫಾರಸು ಮಾಡಲಾಗುತ್ತದೆ. ಈ ಅನುವಾದವನ್ನು ಬಳಸುವ ಮೂಲಕ ಉಂಟಾಗುವ ಯಾವುದೇ ತಪ್ಪು ಅರ್ಥಗಳ ಅಥವಾ ತಪ್ಪು ವ್ಯಾಖ್ಯಾನಗಳ ಬಗ್ಗೆ ನಾವು ಹೊಣೆಗಾರರಲ್ಲ.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->