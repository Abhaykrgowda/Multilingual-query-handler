"""Small evaluation harness for retrieval metrics.

Provides Recall@K and MRR calculation and a tiny CLI/example.
"""
from typing import List, Iterable
import argparse
import json


def recall_at_k(preds: Iterable[Iterable[str]], truths: Iterable[str], k: int = 5) -> float:
	preds = list(preds)
	truths = list(truths)
	if not truths:
		return 0.0
	hits = 0
	for p, t in zip(preds, truths):
		topk = list(p)[:k]
		if t in topk:
			hits += 1
	return hits / len(truths)


def mrr(preds: Iterable[Iterable[str]], truths: Iterable[str]) -> float:
	preds = list(preds)
	truths = list(truths)
	if not truths:
		return 0.0
	rr_sum = 0.0
	for p, t in zip(preds, truths):
		try:
			rank = list(p).index(t) + 1
			rr_sum += 1.0 / rank
		except ValueError:
			rr_sum += 0.0
	return rr_sum / len(truths)


def load_jsonl(path: str):
	with open(path, "r", encoding="utf-8") as f:
		for line in f:
			yield json.loads(line)


def parse_predictions_and_truths(path: str):
	"""Expect each line to be a JSON object with `preds` (list) and `truth` (str).

	Example line: {"preds": ["id1","id2"], "truth": "id2"}
	"""
	preds = []
	truths = []
	for obj in load_jsonl(path):
		preds.append(obj.get("preds", []))
		truths.append(obj.get("truth"))
	return preds, truths


def main():
	parser = argparse.ArgumentParser()
	parser.add_argument("--predictions", help="Path to predictions JSONL file", required=False)
	parser.add_argument("--k", help="Value of K for Recall@K", type=int, default=5)
	args = parser.parse_args()

	if args.predictions:
		preds, truths = parse_predictions_and_truths(args.predictions)
	else:
		# Example small dataset
		preds = [["a", "b", "c"], ["x", "y", "z"], ["p", "q"]]
		truths = ["b", "z", "none"]

	r_at_k = recall_at_k(preds, truths, k=args.k)
	rr = mrr(preds, truths)

	print(f"Recall@{args.k}: {r_at_k:.4f}")
	print(f"MRR: {rr:.4f}")


if __name__ == "__main__":
	main()