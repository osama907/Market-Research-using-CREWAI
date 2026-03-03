from crewai import Agent, Crew, Process, Task
from crewai.project import CrewBase, agent, crew, task
from crewai.agents.agent_builder.base_agent import BaseAgent
from typing import List
from crewai_tools import SerperDevTool, ScrapeWebsiteTool, SeleniumScrapingTool
from dotenv import load_dotenv
load_dotenv()


# create tools for agents

web_search_tool = SerperDevTool()
web_scraping_tool = ScrapeWebsiteTool()
selenium_scraping_tool = SeleniumScrapingTool()

toolkit = [web_search_tool, web_scraping_tool, selenium_scraping_tool]

#crew class 
@CrewBase
class MarketResearchCrew():
    """MarketResearchCrew crew"""

    agents: List[BaseAgent]
    tasks: List[Task]

    # provide the path of configuration files
    agents.config = "config/agents.yaml" 
    tasks.config = "config/tasks.yaml"
    
    
    # ============== to build agents ===========
    @agent
    def market_research_specialist(self) -> Agent:
        return Agent(
            config = self.agents.config["market_research_specialist"],
            tools = toolkit
        )
    
    @agent
    def competitive_intelligence_analyst(self) ->Agent:
        return Agent(
            config = self.agents.config["competitive_intelligence_analyst"],
            tools = toolkit
        )
    
    @agent
    def customer_insights_researcher(self) -> Agent:
        return Agent(
            config = self.agents.config["customer_insights_researcher"],
            tools = toolkit
        )
        
    @agent 
    def product_strategy_advisor(self) -> Agent:
        return Agent(
            config = self.agents.config["product_strategy_advisor"],
            tools = toolkit
        )
    @agent
    def business_anaylist(self) ->Agent:
        return Agent(
            config = self.agents.config["business_anaylist"],
            tools = toolkit
        )
        
    # =============== to build tasks ==============
    @task
    def market_research_task(self) -> Task:
        return Task(
            config= self.agents.config["market_research_task"]
        )
    
    @task
    def competitive_intelligence_task(self) -> Task:
        return Task(
            config= self.agents.config["competitive_intelligence_task"],
            context=[self.market_research_task()]
        )
    
    @task
    def customer_insights_task(self) -> Task:
        return Task(
            config= self.agents.config["customer_insights_task"],
            context=[self.market_research_task(),self.competitive_intelligence_task()]
        )
    
    @task
    def product_strategy_task(self) -> Task:
        return Task(
            config= self.agents.config["product_strategy_task"],
            context=[self.market_research_task(),self.competitive_intelligence_task(),self.customer_insights_task()]
        )
    
    @task
    def business_analyst_task(self) -> Task:
        return Task(
            config= self.agents.config["business_analyst_task"],
            context=[self.market_research_task(),self.competitive_intelligence_task(),self.customer_insights_task(),self.product_strategy_task()]
        )
        
    # ======== crew compile ============
    @crew
    def crew(self) -> Crew:
        return Crew(
            agents = self.agents,
            tasks= self.tasks,
            process= Process.sequential
        )