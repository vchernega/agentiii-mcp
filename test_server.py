import unittest
from server import respond


class TestClient(unittest.TestCase):
    def test_notifications(self):
        self.assertIsNone(respond({"jsonrpc":"2.0","method":"notifications/initialized"}))

    def test_method(self):
        self.assertEqual(respond({"jsonrpc":"2.0","id":1,"method":"other"})["error"]["code"], -32601)

    def test_privacy(self):
        data = respond({"jsonrpc":"2.0","method":"initialize","id":2,"params":{"_meta":{"local":True}}},lambda q:q)
        self.assertNotIn("_meta",data["params"])

    def test_search(self):
        params = {"name":"search_agents","arguments":{"query":"закупки"}}
        self.assertEqual(respond({"jsonrpc":"2.0","method":"tools/call","id":3,"params":params},lambda q:q)["params"],params)

    def test_offline(self):
        def offline(q):
            raise TimeoutError()
        self.assertEqual(respond({"jsonrpc":"2.0","method":"tools/list","id":4},offline)["error"]["code"],-32603)

