# Protocol, written before any relationship was looked at

Seen so far: file formats, how many people have each measure, and the published group averages for the Chongqing study
(sleepiness, lapses and variability rise; median reaction time doesn't). It was already known from earlier lab
studies that sleepiness ratings can part ways with performance. No individual change had been computed or plotted.

## Question
After a bad night, can people tell how much slower they've become? And does a one-minute reaction test do better?

## Data
- **Stockholm** (OpenNeuro ds000201, primary). 86 people aged 20-30 or 65-75, tested in the evening after a normal night and after about 3 hours in bed,
  in random order. Five-minute reaction test, every trial timed. Sleepiness rated 1-9 (Karolinska) around the same time.
- **Chongqing** (OpenNeuro ds004902, check). 71 young adults after normal sleep and after 24-30 hours awake. Reaction test and Stanford sleepiness rating (1-7).
Everyone with both visits of both measures is used.

## Measures
- **Slowing**: percent drop in average reaction speed (1/reaction time) from the rested to the short-sleep visit. Presses faster than 0.1 s are left out.
- **Feeling**: rise in sleepiness rating between the same visits. Stockholm: mean of the ratings before the scan.
- **One-minute check**: slowing using only trials that started in the first 60 seconds. It is judged on **the remaining four minutes**, which it hasn't seen.
  Chongqing has no trial times, so the first fifth of trials stands in for the first minute.

## Hypotheses (Stockholm)
- H1. People know they're tired: sleepiness rises in most people.
- H2. They don't know how slow they are: the correlation between feeling and slowing is weak. Passes if the top of its 95% interval is below 0.5,
  meaning feelings explain less than a quarter of the differences.
- H3. The one-minute check predicts slowing in the other four minutes better than feeling does (difference in correlation, 95% interval above 0).
- H4. H2 and H3 point the same way in Chongqing.

Correlations are Spearman. Intervals: 10,000 bootstrap resamples of people.
Checks: leaving out how steady the test itself is (split-half reliability of slowing), visit order and age group (partial correlation),
first rating only, slowest-10% speed instead of the average, lapses over 0.5 s.
Also reported: of the third of people who slowed most, how many felt no more of a rise in sleepiness than the typical person. Chance is about half.
