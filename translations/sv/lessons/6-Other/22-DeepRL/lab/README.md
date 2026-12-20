# Träna Mountain Car så att den tar sig ut

Laborationsuppgift från [AI for Beginners Curriculum](https://github.com/microsoft/ai-for-beginners).

## Uppgift

Ditt mål är att träna en RL-agent att styra [Mountain Car](https://gymnasium.farama.org/environments/classic_control/mountain_car/) i Gymnasium.

<img alt="Mountain Car" src="../../../../../../translated_images/sv/mountaincar.f7b7a7f6d4f9933b.webp" width="300"/>

## Miljön

Mountain Car består av en bil som sitter fast i en dal. Målet är att nå flaggan på den högra kullen. Åtgärderna är att accelerera åt vänster, accelerera åt höger eller inte accelerera. Observationerna är position och hastighet. Varje steg ger en belöning på -1; en episod avslutas när målet nås eller avkortas när tidsgränsen nås.

## Startanteckningsbok

Börja laborationen genom att öppna [MountainCar.ipynb](MountainCar.ipynb)

## Att göra

Anpassa CartPole-koden från lektionen till Mountain Car. Gymnasium ger alla miljöer samma gränssnitt, men algoritmen måste ändå passa miljöns observationer, åtgärder, belöningar och avslutsvillkor. Mountain Car har två observationer (position och hastighet) och tre åtgärder, och belöningarna skiljer sig från CartPoles.

När du är klar testar du din tränade policy på många separata episoder och jämför den med den slumpmässiga baslinjen från anteckningsboken. Anteckna dina seed-värden och inställningar så att andra kan upprepa din körning.

## Att ta med sig

Gymnasium ger alla miljöer samma gränssnitt, så det är ofta enkelt att prova en RL-algoritm på en ny miljö. Du måste ändå kontrollera att algoritmen passar miljöns observationer, åtgärder och belöningar.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Ansvarsfriskrivning**:
Detta dokument har översatts med hjälp av AI-översättningstjänsten [Co-op Translator](https://github.com/Azure/co-op-translator). Även om vi strävar efter noggrannhet, var vänlig notera att automatiska översättningar kan innehålla fel eller brister. Det ursprungliga dokumentet på dess modersmål bör betraktas som den auktoritativa källan. För kritisk information rekommenderas professionell mänsklig översättning. Vi ansvarar inte för några missförstånd eller feltolkningar som uppstår till följd av användningen av denna översättning.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->