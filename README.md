# Axon

Websites en hosting voor zzp'ers en kleine bedrijven.

Bekijk de [portfolio](https://snefhew.github.io/axon/werk/) en de twee betaalde opdrachten.

## Le Grand Service

Een rit naar Schiphol begint met twee adressen. PDOK helpt bij de invoer. OpenRouteService levert afstand en reistijd voor de prijsberekening. De reiziger controleert de prijs en stuurt een aanvraag via WhatsApp.

[Website](https://legrandservice.nl/) · [Code](https://github.com/snefhew/legrandtaxi)

## Mentink op Maat

Een administratiekantoor heeft naast de dienstenpagina’s een kennisbank voor ondernemers. Een Python-script zet Markdown om in statische pagina’s en werkt de sitemap bij.

[Website](https://mentinkopmaat.nl/) · [Projectbeschrijving](https://snefhew.github.io/axon/werk/mentink-op-maat/)

## Deze site lokaal bekijken

Start `python -m http.server 4310` vanuit deze map en open http://localhost:4310/. De gegenereerde HTML staat in de repository. Na wijzigingen in `content/pages.md` bouw je de pagina’s opnieuw met `python build_pages.py`.

Voor livegang nog invullen: e-mailadres/FormSubmit in het contactformulier, KvK- en btw-nummer in de footer, eigen domein.
