## 1. What is a judgment pool?

It is the union of candidate documents retrieved for each query within a chosen rank depth.

## 2. Why pool multiple runs?

Reviewing their union represents candidates found by different ranking methods.

## 3. Who uses the queue?

A search evaluator preparing work for human relevance assessors.

## 4. Which evidence is retained?

Each queued pair carries the run names and ranks that qualified it.

## 5. Which language runs the tool?

Python executes the CSV reader and queue builder.

## 6. Does it need a search engine?

No. It consumes exported ranked results using standard library modules.

## 7. What resources are required?

Use Python 3.9+ and enough memory for the input keys, assessed pairs and pooled candidates.

## 8. How do I install it?

Download the source and open the directory containing pool.py.

## 9. How do I configure pooling depth?

Pass --depth with a positive integer. The default is ten.

## 10. How do I run the example?

Run python pool.py examples/runs.csv examples/judged.csv --depth 2.

## 11. Where are the implementation and fixtures?

pool.py contains parsing and selection, examples contains CSV exports and tests contains regression cases.

## 12. How are candidates prioritized?

Within each query, best rank wins, followed by more supporting runs and then document ID.

## 13. What inputs do I supply?

A run,query,document,rank CSV and a query,document CSV of completed assessments.

## 14. What output can I save?

Redirect stdout to a JSON file containing ordered candidates and contributing ranks.

## 15. Can I work on a subset of queries?

Filter the ranked export to the desired query IDs before running.

## 16. How does invalid input behave?

The CLI exits with status 2 and prints a diagnostic to stderr.

## 17. Why did a high-ranked document disappear?

Check whether that query-document pair already appears in the judgments file.

## 18. How do I investigate unexpected duplicates?

Compare the exact IDs, including case and surrounding whitespace.

## 19. How do I run tests?

From the root use python -m unittest discover -s tests -v.

## 20. How can I propose a tie-break change?

Submit an example with tied ranks across runs and the expected queue order.

## 21. What is the main limitation?

Documents absent from the selected depth of every run cannot enter the pool.

## 22. Can it calculate production search accuracy?

It prepares assessment work. Score retrieval quality separately using collected grades.

## 23. What could be extended?

A blinded assessor export could omit provenance while retaining it for audit.

## 24. What data should I protect?

Query IDs, document IDs and run names appear in saved reports. Use opaque IDs when sharing.

## 25. Where are the exact CSV formats?

The README describes the contract and examples contains complete input files.

