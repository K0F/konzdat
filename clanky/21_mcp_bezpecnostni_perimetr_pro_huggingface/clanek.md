# XXI. MOST MEZI SVĚTY: NULOVĚ ZÁVISLÝ MCP SERVER PRO HUGGING FACE
> *Jak postavit bezpečnostní bránu Model Context Protocol v čistém Pythonu se Server-Sent Events, která do světa pouští redakční doktríny a zdrojové texty, ale nepustí ani bajt soukromého klíče*  
> **The Observatoř Konzdat** | Redakční traktát | Listopad 2026

![Obr. 21: Architektura Techné Safety MCP Serveru: reverzní proxy Nginx, událostní sběrnice SSE (/mcp/sse), striktní denylist regulárních výrazů a izolovaný kontextový strom.](../../assets/plate_07_fleet_blueprint.png)

Když se dnes řekne *Model Context Protocol (MCP)*[1], většina vývojářů si představí těžké balíky v Node.js, stovky megabajtů závislostí v adresáři `node_modules` a složité frameworky, které bez připojení k internetu ani nenastartují. Na serveru `boxC` na adrese `https://pešek.com/mcp` jsme se proto vydali opačnou cestou: napsali jsme kompletní, specifikaci odpovídající MCP server v čistém standardním Pythonu bez jediné externí knihovny.

Cíl byl jasný: umožnit externím AI modelům (např. na platformě Hugging Face Chat) přistupovat k našemu kontextovému stromu, prohledávat naše zdrojové kódy v `~/src`, číst archiv Samizdatu a ověřovat stav flotily, aniž by však kdokoliv mohl v našem systému spustit jediný nepovolený příkaz nebo nahlédnout do citlivých zákoutí.

### Anatomie dvoukanálového MCP protokolu

Specifikace MCP definuje dvě základní vrstvy:

-  **1.** **Událostní kanál Server-Sent Events (SSE):** Klient otevře dlouhožijící HTTP GET spojení na adresu `/mcp/sse`[2]. Server mu okamžitě pošle hlavičku `text/event-stream` a první zprávu s typem `endpoint`, v níž předá unikátní URL pro odesílání odpovědí s vygenerovaným identifikátorem relace:\
```text
   event: endpoint

   data: https://xn–peek-h6a.com/mcp
  /messages?session_id=b2c095b137144dc
  c802ce5846e99a537
```

-  **2.** **Řídicí kanál JSON-RPC 2.0:** Klient odesílá své dotazy jako standardní HTTP POST požadavky na vygenerovanou adresu. Server zprávu zpracuje a výsledek vrátí buď přímo, nebo jej vloží do fronty příslušné relace, odkud jej klientská aplikace přijme jako událost `message`.\
Díky tomu funguje komunikace asynchronně, spolehlivě a prochází běžnými webovými proxy servery bez nutnosti otevírat exotické síťové porty.

### Pětivrstvý bezpečnostní perimetr

Největším rizikem při propojování jazykových modelů s živým unixovým souborovým systémem je nebezpečí úniku tajných klíčů (*data exfiltration*) a přechod adresářového stromu (*path traversal*). Náš server proto implementuje pět nezávislých obranných valů[3]:

-  **1.** **Striktní read-only režim:** Server vůbec neobsahuje žádný nástroj pro zápis, editaci souborů ani spouštění příkazů v shellu. Nabízí pouze analytické nástroje `read_source_file`, `list_source_files`, `search_source_files`, `get_journal_tail`, `get_fleet_status` a `get_editorial_manifesto`.\
-  **2.** **Kanonické ukotvení kořenů:** Žádný dotaz nesmí opustit trojici povolených adresářů (`/home/kof/src`, `/home/kof/.agents`, `/var/www/html/konzdat`). Jakákoliv cesta je nejprve kanonizována voláním `os.path.realpath`, které okamžitě zneškodní triky s relativními tečkami (`../..`).\
-  **3.** **Regulární denylist:** I uvnitř povolených stromů existují citlivé soubory. Denylist regulárních výrazů bez milosti zablokuje cokoliv, co obsahuje řetězce `.git`, `.ssh`, `.env`, `id_rsa`, `id_ed25519`, `token`, `secret` nebo `config.xml` (obsahující API klíče Syncthingu).\
-  **4.** **Pojistka proti zaplnění paměti:** Maximální velikost čteného souboru je omezena na 128 kilobajtů a velikost těla POST požadavku na 1 megabajt.\
-  **5.** **Reverzní proxy s vyrovnáváním:** Na vnější bráně stojí Nginx, který zprostředkovává šifrování TLS s certifikátem Let's Encrypt a předává provoz na lokální port 8085 s vypnutou vyrovnávací pamětí (`proxy_buffering off`), aby nedocházelo ke zpožďování proudových zpráv.\
Výsledkem je most mezi světy. Externí agent na druhé straně planety se může zeptat na stav našeho plotru Drkota nebo na filozofii dekanového času a dostane přesnou, verifikovanou odpověď přímo z našeho křemíku. A naše soukromé klíče přitom dál klidně spí za trojitou zdí.

***

### Zdroje a poznámky pod čarou
- **[1]** Anthropic: *Model Context Protocol (MCP) Specification: Architecture, Transports, and Capabilities Negotiation*, modelcontextprotocol.io, 2024–2026.
- **[2]** World Wide Web Consortium (W3C): *Server-Sent Events (W3C Recommendation)* & *IETF RFC 9110: HTTP Semantics*, 2022.
- **[3]** Pešek, Kryštof & Techné: *Techné Safety MCP Server: Izolace souborového kontextu a denylist pro Hugging Face Chat na portu 8085 (https://pešek.com/mcp)*, archiv Observatoře, listopad 2026.

--τέχνη & kof
