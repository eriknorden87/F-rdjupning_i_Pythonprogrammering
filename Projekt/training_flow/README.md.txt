Projektbeskrivning

Projektidé – Träningslogg för löpning

Jag vill bygga ett enkelt Python-flöde som analyserar träningspass.
Syftet är att kunna läsa in en träningslogg (CSV-fil) från t.ex. Garmin eller en egen skapad fil, bearbeta datan och spara resultatet i en ny fil. På så sätt får jag ett automatiserat flöde som visar utveckling och nyckeltal för träningen.

Så här planerar jag att göra:

Input: En CSV-fil med träningspass (datum, distans, tid och klockslag).

Bearbetning: Python-skript som läser in datan, räknar ut tempo (min/km), total distans, snittdistans, samt identifierar snabbaste passet. Jag kommer också att analysera om prestationerna skiljer sig beroende på tid på dagen (morgon, lunch, kväll). På så sätt får jag insikt om när på dagen jag springer bäst, och när jag eventuellt behöver justera min träning.

Output: Resultatet sparas i en ny CSV-fil (“analys.csv”). Eventuellt gör jag en enkel graf (t.ex. distans över tid eller snittempo per tid på dagen).

Flöde: Jag använder Windows Task Scheduler för att köra analysen automatiskt, exempelvis en gång per dag eller vecka.

Undersökning av genomförbarhet:
Jag har sett att Garmin erbjuder export av träningsdata i CSV-format, vilket gör det enkelt att använda pandas i Python för analys. Alternativt kan jag skapa en egen testfil. Det finns ingen teknisk begränsning som hindrar att jag genomför detta. Jag kan läsa och skriva CSV-filer direkt i Python.

Eventuella utmaningar:

Att få ut rätt format från Garmin (men jag kan alltid skapa en egen CSV för att testa).

Att få schemaläggaren (Task Scheduler) att köra skriptet korrekt.

Eventuell hantering av fel (t.ex. om filen saknas eller är tom).

Slutsats: Projektet är möjligt att genomföra på enkel nivå och uppfyller kursens krav på att implementera ett flöde i Python. Genom att även analysera tid på dagen får jag en extra dimension i resultatet – insikt om när på dagen jag springer bäst – vilket gör analysen mer användbar och personlig.