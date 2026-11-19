# XXI. MOST MEZI SVĚTY: NULOVĚ ZÁVISLÝ MCP SERVER PRO HUGGING FACE
> *Jak postavit bezpečnostní bránu Model Context Protocol v čistém Pythonu se Server-Sent Events, která do světa pouští redakční doktríny a zdrojové texty, ale nepustí ani bajt soukromého klíče*  
> **The Observatoř Konzdat** | Redakční traktát | Listopad 2026

![Obr. 21: Architektura Techné Safety MCP Serveru: reverzní proxy Nginx, událostní sběrnice SSE (/mcp/sse), striktní denylist regulárních výrazů a izolovaný kontextový strom.](../../assets/plate_07_fleet_blueprint.png)

Když se dnes řekne *Model Context Protocol (MCP)*, většina vývojářů si představí těžké balíky v Node.js, stovky megabajtů závislostí v adresáři __CODE_0__ a složité frameworky, které bez připojení k internetu ani nenastartují. Na serveru __CODE_1__ na adrese __CODE_2__ jsme se proto vydali opačnou cestou: napsali jsme kompletní, specifikaci odpovídající MCP server v čistém standardním Pythonu bez jediné externí knihovny.

Cíl byl jasný: umožnit externím AI modelům (např. na platformě Hugging Face Chat) přistupovat k našemu kontextovému stromu, prohledávat naše zdrojové kódy v __CODE_0__, číst archiv Samizdatu a ověřovat stav flotily, aniž by však kdokoliv mohl v našem systému spustit jediný nepovolený příkaz nebo nahlédnout do citlivých zákoutí.

### Anatomie dvoukanálového MCP protokolu

Specifikace MCP definuje dvě základní vrstvy:

**1.**\ **Událostní kanál Server-Sent Events (SSE):** Klient otevře dlouhožijící HTTP GET spojení na adresu __CODE_0__. Server mu okamžitě pošle hlavičku __CODE_1__ a první zprávu s typem __CODE_2__, v níž předá unikátní URL pro odesílání odpovědí s vygenerovaným identifikátorem relace:

   ```text

   event: endpoint

   data: https://xn–peek-h6a.com/mcp/messages?session_id=b2c095b137144dcc802ce5846e99a537

   ```

**2.**\ **Řídicí kanál JSON-RPC 2.0:** Klient odesílá své dotazy jako standardní HTTP POST požadavky na vygenerovanou adresu. Server zprávu zpracuje a výsledek vrátí buď přímo, nebo jej vloží do fronty příslušné relace, odkud jej klientská aplikace přijme jako událost __CODE_0__.

Díky tomu funguje komunikace asynchronně, spolehlivě a prochází běžnými webovými proxy servery bez nutnosti otevírat exotické síťové porty.

### Pětivrstvý bezpečnostní perimetr

Největším rizikem při propojování jazykových modelů s živým unixovým souborovým systémem je nebezpečí úniku tajných klíčů (*data exfiltration*) a přechod adresářového stromu (*path traversal*). Náš server proto implementuje pět nezávislých obranných valů:

**1.**\ **Striktní read-only režim:** Server vůbec neobsahuje žádný nástroj pro zápis, editaci souborů ani spouštění příkazů v shellu. Nabízí pouze analytické nástroje __CODE_0__, __CODE_1__, __CODE_2__, __CODE_3__, __CODE_4__ a __CODE_5__.

**2.**\ **Kanonické ukotvení kořenů:** Žádný dotaz nesmí opustit trojici povolených adresářů (__CODE_0__, __CODE_1__, __CODE_2__). Jakákoliv cesta je nejprve kanonizována voláním __CODE_3__, které okamžitě zneškodní triky s relativními tečkami (__CODE_4__).

**3.**\ **Regulární denylist:** I uvnitř povolených stromů existují citlivé soubory. Denylist regulárních výrazů bez milosti zablokuje cokoliv, co obsahuje řetězce __CODE_0__, __CODE_1__, __CODE_2__, __CODE_3__, __CODE_4__, __CODE_5__, __CODE_6__ nebo __CODE_7__ (obsahující API klíče Syncthingu).

**4.**\ **Pojistka proti zaplnění paměti:** Maximální velikost čteného souboru je omezena na 128 kilobajtů a velikost těla POST požadavku na 1 megabajt.

**5.**\ **Reverzní proxy s vyrovnáváním:** Na vnější bráně stojí Nginx, který zprostředkovává šifrování TLS s certifikátem Let's Encrypt a předává provoz na lokální port 8085 s vypnutou vyrovnávací pamětí (__CODE_0__), aby nedocházelo ke zpožďování proudových zpráv.

Výsledkem je most mezi světy. Externí agent na druhé straně planety se může zeptat na stav našeho plotru Drkota nebo na filozofii dekanového času a dostane přesnou, verifikovanou odpověď přímo z našeho křemíku. A naše soukromé klíče přitom dál klidně spí za trojitou zdí.

--τέχνη & kof
