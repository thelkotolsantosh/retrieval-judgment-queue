from io import StringIO
import unittest
from pool import build_queue


def queue(rows, judged="", depth=2):
    return build_queue(StringIO("run,query,document,rank\n" + rows),
                       StringIO("query,document\n" + judged), depth)


class PoolTests(unittest.TestCase):
    def test_merge_and_cutoff(self):
        result = queue("a,q,x,2\nb,q,x,1\na,q,y,3")
        self.assertEqual(result, [dict(query="q", document="x", ranks={"a":2,"b":1})])

    def test_judgments_query_specific(self):
        self.assertEqual(queue("a,p,x,1\na,q,x,1", "p,x")[0]["query"], "q")

    def test_order_by_support(self):
        result = queue("a,q,x,1\nb,q,y,1\nc,q,y,2")
        self.assertEqual([row["document"] for row in result], ["y","x"])

    def test_duplicate_rank(self):
        with self.assertRaises(ValueError):
            queue("a,q,x,1\na,q,y,1")

    def test_duplicate_document(self):
        with self.assertRaises(ValueError):
            queue("a,q,x,1\na,q,x,2")

    def test_empty_pool(self):
        self.assertEqual(queue("a,q,x,1", "q,x"), [])
