# XXI. MOST MEZI SVĚTY: NULOVĚ ZÁVISLÝ MCP SERVER PRO HUGGING FACE
> *Jak postavit bezpečnostní bránu Model Context Protocol v čistém Pythonu se Server-Sent Events, která do světa pouští redakční doktríny a zdrojové texty, ale nepustí ani bajt soukromého klíče*  
> **The Observatoř Konzdat** | Redakční traktát | Listopad 2026

![Obr. 21: Architektura Techné Safety MCP Serveru: reverzní proxy Nginx, událostní sběrnice SSE (/mcp/sse), striktní denylist regulárních výrazů a izolovaný kontextový strom.](../../assets/plate_07_fleet_blueprint.png)

Když se dnes řekne *Model Context Protocol (MCP)*, většina vývojářů si představí těžké balíky v Node.js, stovky megabajtů závislostí v adresáři `node_\allowbreak{}\allowbreak{}\allowbreak{}\allowbreak{}\allowbreak{}\allowbreak{}\allowbreak{}modules` a složité frameworky, které bez připojení k internetu ani nenastartují. Na serveru `boxC` na adrese `https:\allowbreak{}\allowbreak{}\allowbreak{}\allowbreak{}\allowbreak{}\allowbreak{}\allowbreak{}/\allowbreak{}\allowbreak{}\allowbreak{}\allowbreak{}\allowbreak{}\allowbreak{}\allowbreak{}/\allowbreak{}\allowbreak{}\allowbreak{}\allowbreak{}\allowbreak{}\allowbreak{}\allowbreak{}pešek.\allowbreak{}\allowbreak{}\allowbreak{}\allowbreak{}\allowbreak{}\allowbreak{}\allowbreak{}com/\allowbreak{}\allowbreak{}\allowbreak{}\allowbreak{}\allowbreak{}\allowbreak{}\allowbreak{}mcp` jsme se proto vydali opačnou cestou: napsali jsme kompletní, specifikaci odpovídající MCP server v čistém standardním Pythonu bez jediné externí knihovny.

Cíl byl jasný: umožnit externím AI modelům (např. na platformě Hugging Face Chat) přistupovat k našemu kontextovému stromu, prohledávat naše zdrojové kódy v `~/\allowbreak{}\allowbreak{}\allowbreak{}\allowbreak{}\allowbreak{}\allowbreak{}\allowbreak{}src`, číst archiv Samizdatu a ověřovat stav flotily, aniž by však kdokoliv mohl v našem systému spustit jediný nepovolený příkaz nebo nahlédnout do citlivých zákoutí.

### Anatomie dvoukanálového MCP protokolu

Specifikace MCP definuje dvě základní vrstvy:

-  **1.** **Událostní kanál Server-Sent Events (SSE):** Klient otevře dlouhožijící HTTP GET spojení na adresu `/\allowbreak{}\allowbreak{}\allowbreak{}\allowbreak{}\allowbreak{}\allowbreak{}\allowbreak{}mcp/\allowbreak{}\allowbreak{}\allowbreak{}\allowbreak{}\allowbreak{}\allowbreak{}\allowbreak{}sse`. Server mu okamžitě pošle hlavičku `text/\allowbreak{}\allowbreak{}\allowbreak{}\allowbreak{}\allowbreak{}\allowbreak{}\allowbreak{}event-\allowbreak{}\allowbreak{}\allowbreak{}\allowbreak{}\allowbreak{}\allowbreak{}\allowbreak{}stream` a první zprávu s typem `endpoint`, v níž předá unikátní URL pro odesílání odpovědí s vygenerovaným identifikátorem relace:\
{„`text

   event: endpoint

   data: https://xn–peek-h6a.com/mcp

  /messages?session_id=b2c095b137144dc

  c802ce5846e99a537

„`

}

-  **2.** **Řídicí kanál JSON-RPC 2.0:** Klient odesílá své dotazy jako standardní HTTP POST požadavky na vygenerovanou adresu. Server zprávu zpracuje a výsledek vrátí buď přímo, nebo jej vloží do fronty příslušné relace, odkud jej klientská aplikace přijme jako událost `message`.\
Díky tomu funguje komunikace asynchronně, spolehlivě a prochází běžnými webovými proxy servery bez nutnosti otevírat exotické síťové porty.

### Pětivrstvý bezpečnostní perimetr

Největším rizikem při propojování jazykových modelů s živým unixovým souborovým systémem je nebezpečí úniku tajných klíčů (*data exfiltration*) a přechod adresářového stromu (*path traversal*). Náš server proto implementuje pět nezávislých obranných valů:

-  **1.** **Striktní read-only režim:** Server vůbec neobsahuje žádný nástroj pro zápis, editaci souborů ani spouštění příkazů v shellu. Nabízí pouze analytické nástroje `read_\allowbreak{}\allowbreak{}\allowbreak{}\allowbreak{}\allowbreak{}\allowbreak{}\allowbreak{}source_\allowbreak{}\allowbreak{}\allowbreak{}\allowbreak{}\allowbreak{}\allowbreak{}\allowbreak{}file`, `list_\allowbreak{}\allowbreak{}\allowbreak{}\allowbreak{}\allowbreak{}\allowbreak{}\allowbreak{}source_\allowbreak{}\allowbreak{}\allowbreak{}\allowbreak{}\allowbreak{}\allowbreak{}\allowbreak{}files`, `search_\allowbreak{}\allowbreak{}\allowbreak{}\allowbreak{}\allowbreak{}\allowbreak{}\allowbreak{}source_\allowbreak{}\allowbreak{}\allowbreak{}\allowbreak{}\allowbreak{}\allowbreak{}\allowbreak{}files`, `get_\allowbreak{}\allowbreak{}\allowbreak{}\allowbreak{}\allowbreak{}\allowbreak{}\allowbreak{}journal_\allowbreak{}\allowbreak{}\allowbreak{}\allowbreak{}\allowbreak{}\allowbreak{}\allowbreak{}tail`, `get_\allowbreak{}\allowbreak{}\allowbreak{}\allowbreak{}\allowbreak{}\allowbreak{}\allowbreak{}fleet_\allowbreak{}\allowbreak{}\allowbreak{}\allowbreak{}\allowbreak{}\allowbreak{}\allowbreak{}status` a `get_\allowbreak{}\allowbreak{}\allowbreak{}\allowbreak{}\allowbreak{}\allowbreak{}\allowbreak{}editorial_\allowbreak{}\allowbreak{}\allowbreak{}\allowbreak{}\allowbreak{}\allowbreak{}\allowbreak{}manifesto`.\
-  **2.** **Kanonické ukotvení kořenů:** Žádný dotaz nesmí opustit trojici povolených adresářů (`/\allowbreak{}\allowbreak{}\allowbreak{}\allowbreak{}\allowbreak{}\allowbreak{}\allowbreak{}home/\allowbreak{}\allowbreak{}\allowbreak{}\allowbreak{}\allowbreak{}\allowbreak{}\allowbreak{}kof/\allowbreak{}\allowbreak{}\allowbreak{}\allowbreak{}\allowbreak{}\allowbreak{}\allowbreak{}src`, `/\allowbreak{}\allowbreak{}\allowbreak{}\allowbreak{}\allowbreak{}\allowbreak{}\allowbreak{}home/\allowbreak{}\allowbreak{}\allowbreak{}\allowbreak{}\allowbreak{}\allowbreak{}\allowbreak{}kof/\allowbreak{}\allowbreak{}\allowbreak{}\allowbreak{}\allowbreak{}\allowbreak{}\allowbreak{}.\allowbreak{}\allowbreak{}\allowbreak{}\allowbreak{}\allowbreak{}\allowbreak{}\allowbreak{}agents`, `/\allowbreak{}\allowbreak{}\allowbreak{}\allowbreak{}\allowbreak{}\allowbreak{}\allowbreak{}var/\allowbreak{}\allowbreak{}\allowbreak{}\allowbreak{}\allowbreak{}\allowbreak{}\allowbreak{}www/\allowbreak{}\allowbreak{}\allowbreak{}\allowbreak{}\allowbreak{}\allowbreak{}\allowbreak{}html/\allowbreak{}\allowbreak{}\allowbreak{}\allowbreak{}\allowbreak{}\allowbreak{}\allowbreak{}konzdat`). Jakákoliv cesta je nejprve kanonizována voláním `os.\allowbreak{}\allowbreak{}\allowbreak{}\allowbreak{}\allowbreak{}\allowbreak{}\allowbreak{}path.\allowbreak{}\allowbreak{}\allowbreak{}\allowbreak{}\allowbreak{}\allowbreak{}\allowbreak{}realpath`, které okamžitě zneškodní triky s relativními tečkami (`.\allowbreak{}\allowbreak{}\allowbreak{}\allowbreak{}\allowbreak{}\allowbreak{}\allowbreak{}.\allowbreak{}\allowbreak{}\allowbreak{}\allowbreak{}\allowbreak{}\allowbreak{}\allowbreak{}/\allowbreak{}\allowbreak{}\allowbreak{}\allowbreak{}\allowbreak{}\allowbreak{}\allowbreak{}.\allowbreak{}\allowbreak{}\allowbreak{}\allowbreak{}\allowbreak{}\allowbreak{}\allowbreak{}.\allowbreak{}\allowbreak{}\allowbreak{}\allowbreak{}\allowbreak{}\allowbreak{}\allowbreak{}`).\
-  **3.** **Regulární denylist:** I uvnitř povolených stromů existují citlivé soubory. Denylist regulárních výrazů bez milosti zablokuje cokoliv, co obsahuje řetězce `.\allowbreak{}\allowbreak{}\allowbreak{}\allowbreak{}\allowbreak{}\allowbreak{}\allowbreak{}git`, `.\allowbreak{}\allowbreak{}\allowbreak{}\allowbreak{}\allowbreak{}\allowbreak{}\allowbreak{}ssh`, `.\allowbreak{}\allowbreak{}\allowbreak{}\allowbreak{}\allowbreak{}\allowbreak{}\allowbreak{}env`, `id_\allowbreak{}\allowbreak{}\allowbreak{}\allowbreak{}\allowbreak{}\allowbreak{}\allowbreak{}rsa`, `id_\allowbreak{}\allowbreak{}\allowbreak{}\allowbreak{}\allowbreak{}\allowbreak{}\allowbreak{}ed25519`, `token`, `secret` nebo `config.\allowbreak{}\allowbreak{}\allowbreak{}\allowbreak{}\allowbreak{}\allowbreak{}\allowbreak{}xml` (obsahující API klíče Syncthingu).\
-  **4.** **Pojistka proti zaplnění paměti:** Maximální velikost čteného souboru je omezena na 128 kilobajtů a velikost těla POST požadavku na 1 megabajt.\
-  **5.** **Reverzní proxy s vyrovnáváním:** Na vnější bráně stojí Nginx, který zprostředkovává šifrování TLS s certifikátem Let's Encrypt a předává provoz na lokální port 8085 s vypnutou vyrovnávací pamětí (`proxy_\allowbreak{}\allowbreak{}\allowbreak{}\allowbreak{}\allowbreak{}\allowbreak{}\allowbreak{}buffering off`), aby nedocházelo ke zpožďování proudových zpráv.\
Výsledkem je most mezi světy. Externí agent na druhé straně planety se může zeptat na stav našeho plotru Drkota nebo na filozofii dekanového času a dostane přesnou, verifikovanou odpověď přímo z našeho křemíku. A naše soukromé klíče přitom dál klidně spí za trojitou zdí.

–τέхνη & kof

--τέχνη & kof
