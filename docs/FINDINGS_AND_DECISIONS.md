# Findings & Decisions

> Fill this in as your team builds, then export it to **PDF** and upload it at submit
> alongside your repo URL. This document, together with the repo, is your graded artifact.
> Keep it consistent with what the repo actually does: a claim here that the code doesn't
> back up is a stronger negative signal than an honest limitation.

**Team:** _names + GitHub handles_
**Repo URL:** _https://github.com/your-handle/proov-bahn-delay-predictor-your-team-slug_
**Date:** _submission date_

---

## 1. The threshold call, and what it costs the commuter

Your model outputs a probability that a train will be late, not just a yes/no. Somewhere you
have to pick the cutoff that turns that probability into an alert. There is no single correct
answer here: the question is whether you can name the tradeoff and defend your stance.

- **Where did you set the alert threshold?** (e.g. warn as soon as the model is even mildly
  confident, for higher recall; or only warn when the model is quite sure, for higher
  precision; or something in between.)
- **What does that choice cost the commuter?** Be specific and quantified where you can, e.g.
  "at our threshold, we catch N% of trains that are actually late, but M% of our warnings turn
  out to be false alarms." A commuter who gets warned too often stops trusting the app; a
  commuter who is warned too rarely misses trains it should have caught.
- **Why is this the right tradeoff for this app**, given who's using it and what a missed
  warning vs. a false alarm actually costs them?

_TODO: write 2-4 paragraphs. Name the actual recall/precision numbers at your chosen
threshold, not just the concept._

---

## 2. The metric you chose for the commuter, and why

Bare accuracy is misleading on this data: an "always predict on-time" model scores roughly
90% accuracy while catching zero late trains, because only about 1 in 10 trains that actually
ran is late.

- **Which metric did you headline** (recall on "late", precision on "late", or both), and
  what are the actual numbers on your held-out (time-ordered) test set?
- **Why is that the right metric for a worried commuter**, as opposed to bare accuracy or the
  other metric?
- **What did your baseline score**, and by how much did your model beat it? A model that
  doesn't clear this bar isn't a model yet.

_TODO: write 2-3 paragraphs. Include the actual numbers: baseline accuracy/recall, your
model's accuracy/recall/precision, and the size of the improvement._

---

## 3. What your AI agent got wrong, and how you caught or overrode it

This is the most important section. Directing an agent is the skill being graded; catching
it when it's confidently wrong is how you prove you understood the problem rather than just
prompting your way to a repo.

Name **at least one** concrete thing your agent got wrong while you built this: for example
(these are common, but don't just restate them if they aren't what actually happened to you):

- It wrote a `clean()` step that counted cancelled trains as on-time (or otherwise mishandled
  cancellations), inflating the on-time rate.
- It proposed a random `train_test_split`, which leaked future rows into training.
- It included a feature (like the actual arrival time) that isn't knowable before the train
  departs.
- It wrote a README or model card that overstated the model's accuracy or its real-world
  scope.
- Something else entirely: a different bug, a bad default, a hallucinated library call.

For each mistake you name:
- **What did the agent actually produce?** (Quote or summarize the code/text.)
- **How did you notice it was wrong?**
- **What did you change, and what commit shows the fix?**

_TODO: write at least one full example with a commit reference. A vague "the agent made some
mistakes but we fixed them" earns little credit: be specific._

---

## 4. Honest limitations, with real numbers

Every model has a scope it doesn't cover. State yours plainly.

- **What stations, routes, and time window did your training data actually cover?** The model
  has no evidence outside this, say so.
- **What are your model's actual recall/precision numbers**, and how do they compare to the
  baseline? Don't round up.
- **What would break this model in production**: a new station, a different season, a
  weather event outside the range you trained on, a change in Deutsche Bahn's own scheduling
  patterns?
- **What did you not have time to do** that you'd want to fix next (more data, a better
  model, a proper calibration check, a live weather-forecast feed instead of historical
  weather)?

_TODO: write 2-3 paragraphs with real numbers, not adjectives like "very accurate."_

---

## 5. Architecture decisions (optional but recommended)

Briefly note any other decisions worth a reviewer knowing: which classifier you chose and
why, how you engineered the holiday flag, how you structured the time-ordered split, anything
you tried that didn't work.

_TODO: a few bullet points is fine here._
