#!/usr/bin/env python3
import unittest
from omni_memory import OmniMemory

class TestOmniMemory(unittest.TestCase):
    def test_remember_chained(self):
        m = OmniMemory()
        h1 = m.remember("lingguang", "内核部署完成", at=1000)
        h2 = m.remember("lingguang", "共享大脑同步", at=2000)
        self.assertNotEqual(h1, h2)
        self.assertTrue(m.trace())
    def test_recall_filters(self):
        m = OmniMemory()
        m.remember("a", "部署内核", tags=["deploy"], at=1000)
        m.remember("b", "同步大脑", tags=["sync"], at=2000)
        self.assertEqual(len(m.recall(keyword="内核")), 1)
        self.assertEqual(len(m.recall(tag="sync")), 1)
        self.assertEqual(len(m.recall(node="b")), 1)
        self.assertEqual(len(m.recall(since=1500)), 1)
        self.assertEqual(m.recall(keyword="不存在"), [])
    def test_trace_detects_tamper(self):
        m = OmniMemory()
        m.remember("a", "原话", at=1000)
        m._entries[0]["content"] = "被改"
        self.assertFalse(m.trace())
    def test_converge_superset(self):
        m1, m2 = OmniMemory("m1"), OmniMemory("m2")
        m1.remember("a", "事件一", at=1000)
        m2.remember("b", "事件二", at=2000)
        m1.remember("a", "事件三", at=3000)
        n = m1.converge(m2.export())
        self.assertEqual(n, 3)
        self.assertTrue(m1.trace())
        self.assertEqual(m1.recall(node="b")[0]["content"], "事件二")
    def test_converge_dedup(self):
        m1, m2 = OmniMemory("m1"), OmniMemory("m2")
        m1.remember("a", "同一条", at=1000)
        m2.remember("a", "同一条", at=1000)
        self.assertEqual(m1.converge(m2.export()), 1)
    def test_digest_cross_node(self):
        m1, m2 = OmniMemory("x"), OmniMemory("y")
        m1.remember("a", "事件", at=1000, tags=["t"])
        m2.remember("a", "事件", at=1000, tags=["t"])
        self.assertEqual(m1.digest(), m2.digest())
    def test_stats(self):
        m = OmniMemory()
        m.remember("a", "一", at=1000); m.remember("b", "二", at=2000)
        s = m.stats()
        self.assertEqual(s["total"], 2)
        self.assertEqual(s["nodes"], {"a": 1, "b": 1})
        self.assertTrue(s["chain_ok"])

if __name__ == "__main__":
    unittest.main()
