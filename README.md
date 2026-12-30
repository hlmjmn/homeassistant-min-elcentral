# Min elcentral - Home Assistant-app (prototyp 0.1.0)

## Installation
1. Packa upp ZIP-filen och lagg mappen `min-elcentral-repo` i ett GitHub-repository.
2. I Home Assistant: Installningar > Appar > Appbutik > meny > Repositories. Lagg till repository-URL.
3. Installera **Min elcentral**, starta appen och aktivera **Visa i sidofaltet**.

## Funktioner och begransningar
- Originalets HTML, CSS, JavaScript och grunddata ar bevarade.
- Serverlagring av localStorage-nyckeln `central-hemma` sker i `/data/state.json`.
- En forsta synkronisering laser serverns sparade data till webblasaren.
- **Ingen Home Assistant-sensorintegration eller livevarden annu.**
- Originalet laddar jsPDF fran externt CDN. PDF-export kan darfor krava internet.
- Testa forst i en separat Home Assistant-installation och gor backup.
- Prototypen ar avsedd for privat, betrodd Home Assistant-miljo via ingress, inte publik exponering.
- Vid flera samtidiga webblasare kan den senast sparade versionen skriva over andras andringar.
