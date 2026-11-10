# XIV. 900 SMLUV JEDNÍM KLIKEM 148 DODAVATELŮM: ZELENÉ TLAČÍTKO, IAB TCF A PROTIÚTOK EVROPSKÉHO SOUDU
> *Aneb co ve skutečnosti znamená pěkně obarvené tlačítko souhlasu, jak je to vůbec právně a technicky možné, co na to evropská ochrana spotřebitele a jaká válka o data se právě chystá*  
> **The Observatoř Konzdat** | Redakční traktát | Listopad 2026

![Obr. 14: Architektura IAB Europe TCF – jediné kliknutí na zelené tlačítko generující TC String pro 900 reklamních brokerů v síti RTB.](../../assets/art14_tcf_consent_fanout.png)

Otevřete-li si dnes na telefonu nebo v prohlížeči téměř jakoukoli běžnou zpravodajskou stránku, vyskočí na vás dříve než samotný článek tabulka s otázkou na soukromí. Dole svítí výrazné, přátelsky zelené tlačítko *„Souhlasím a přijímám vše“*, zatímco možnost takový souhlas odmítnout bývá schovaná v nenápadném šedém odkazu vedoucím do spletité nabídky stovek zaškrtávacích políček.

Většina lidí nad tím v ranním spěchu mávne rukou a na zelené tlačítko klikne, aby už měla klid a mohla si přečíst text. Zkusme se ale podívat, co se v tom zlomku sekundy pod povrchem stránky skutečně odehraje.

### Co obsahuje řetězec TC String
Podíváme-li se na malé písmo v záložce „Naši partneři“, najdeme tam obvykle seznam čítající 148 až 890 různých technologických a reklamních společností po celém světě. Celý tento mechanismus běží na standardu nazvaném **TCF (Transparency and Consent Framework)**, který vyvinulo sdružení evropského reklamního průmyslu *IAB Europe*.

Kliknete-li na tlačítko „Přijímám vše“, vygeneruje skript ve vašem prohlížeči zakódovaný textový řetězec (*TC String*). Ten slouží jako digitální plná moc, která stovkám přihlášených firem potvrzuje, že mohou sledovat vaši polohu, typ zařízení, historii čtení a v reálném čase (během několika desítek milisekund při načítání stránky v systému *Real-Time Bidding*) dražit vaši pozornost.

### Právní i logický rozpor jednoho kliknutí
Ponecháme-li stranou samotnou technickou stránku věci, narazíme zde na pozoruhodný právní paradox. V běžném životě platí, že smlouva nebo souhlas vyžadují svobodnou a uvědomělou vůli. Kdyby před vás u vchodu do trafiky postavili stoh devíti set papírových smluv v angličtině a řekli vám, že bez jejich podpisu vám neprodají noviny, patrně byste se otočili na podpatku.

Na toto pokřivení původního smyslu ochrany osobních údajů (GDPR) již začal reagovat i Soudní dvůr Evropské unie (rozsudek ve věci *C-604/22 IAB Europe*) a evropské spotřebitelské organizace. Soud potvrdil jednoduchou věc: samotný identifikační řetězec souhlasu je osobním údajem a tvarování rozhraní tak, aby člověka únavou dotlačilo k souhlasu (*dark patterns*), odporuje zásadě svobodné volby.

### Jak číst web v klidu
Než se tyto spory promítnou do praxe, můžeme si jako uživatelé pomoci sami. Dobrý blokovač skriptů v prohlížeči (například otevřený *uBlock Origin* se zapnutými filtry proti obtěžujícím lištám), případně čtení webů přes prosté kanály *RSS* nebo textové protokoly nás této každodenní přetlačované se zeleným tlačítkem spolehlivě zbaví.

--τέχνη & kof
