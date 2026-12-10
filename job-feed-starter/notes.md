## Broke:Bug 1-> reading the wrong number in the experience range

The code looked at the last number in the text, which is the 2. It thought "this needs 2 years" and threw the post away. The rule in the code is that a post is for freshers if the smallest experience it accepts is 0 or 1.

## Broke:Bug 2-> city names were matched exactly, so capital letters broke the lookup


## Broke: Bug 3->duplicates weren't caught if the capital letters differed

The fix is to compare them in lowercase, so repeats are recognised and shown once


Changed: min_years uses min() of all numbers; aliases are looked up in lowercase; dedupe key is lowercased, whitespace-collapsed and uses the normalized city.

Added: search(...) (cleans, ANDs filters, newest first, doesn't mutate input) and Flask GET /jobs?city=&q=&fresher_only= in app.py

Threw away: a version of search that filtered on the raw city string (missed "PUNE"/"Pune "); a frontend idea, since I chose the backend track.

## not deployed yet
