from .api import agents, threads
from .agent import ReqalyAgent
from .thread import ReqalyThread
from .tools import AgentPressTools, MCPTools


class Reqaly:
    def __init__(self, api_key: str, api_url="https://api.reqaly.com/v1"):
        self._agents_client = agents.create_agents_client(api_url, api_key)
        self._threads_client = threads.create_threads_client(api_url, api_key)

        self.Agent = ReqalyAgent(self._agents_client)
        self.Thread = ReqalyThread(self._threads_client)
