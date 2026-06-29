"""
LangGraph agent for content generation
"""
from typing import TypedDict, Annotated
from langgraph.graph import StateGraph, END
from langchain_openai import ChatOpenAI
from langchain.schema import HumanMessage

from app.core.config import settings


class ContentState(TypedDict):
    """Content generation state"""
    user_profile: dict
    content_type: str
    topic: str
    tone: str
    length: str
    hashtags: bool
    cta: bool
    generated_content: str
    hashtags_list: list


class ContentAgent:
    """Content generation agent using LangGraph"""
    
    def __init__(self):
        self.llm = ChatOpenAI(
            api_key=settings.OPENAI_API_KEY,
            model=settings.OPENAI_MODEL,
            temperature=settings.OPENAI_TEMPERATURE,
        )
    
    def create_workflow(self) -> StateGraph:
        """Create LangGraph workflow for content generation"""
        workflow = StateGraph(ContentState)
        
        workflow.add_node("generate_content", self._generate_content)
        workflow.add_node("generate_hashtags", self._generate_hashtags)
        workflow.add_node("optimize_seo", self._optimize_seo)
        
        workflow.set_entry_point("generate_content")
        
        workflow.add_edge("generate_content", "generate_hashtags")
        workflow.add_edge("generate_hashtags", "optimize_seo")
        workflow.add_edge("optimize_seo", END)
        
        return workflow.compile()
    
    def _generate_content(self, state: ContentState) -> ContentState:
        """Generate content based on profile and parameters"""
        prompt = f"""
        You are a LinkedIn expert content writer. Generate a {state['content_type']} post for LinkedIn.
        
        User Profile:
        - Writing Style: {state['user_profile'].get('writing_style')}
        - Tone: {state['tone']}
        - Industry: {state['user_profile'].get('industry')}
        
        Requirements:
        - Topic: {state['topic']}
        - Length: {state['length']}
        - Include CTA: {state['cta']}
        
        Generate engaging, professional LinkedIn content.
        """
        
        response = self.llm.invoke([HumanMessage(content=prompt)])
        state['generated_content'] = response.content
        return state
    
    def _generate_hashtags(self, state: ContentState) -> ContentState:
        """Generate relevant hashtags"""
        if not state['hashtags']:
            state['hashtags_list'] = []
            return state
        
        prompt = f"""
        Generate 5-10 relevant hashtags for this LinkedIn post:
        
        {state['generated_content']}
        
        Return only hashtags, one per line.
        """
        
        response = self.llm.invoke([HumanMessage(content=prompt)])
        state['hashtags_list'] = response.content.strip().split('\n')
        return state
    
    def _optimize_seo(self, state: ContentState) -> ContentState:
        """Optimize content for SEO and engagement"""
        prompt = f"""
        Optimize this LinkedIn post for maximum SEO and engagement:
        
        {state['generated_content']}
        
        Ensure:
        1. Strong opening hook
        2. Clear value proposition
        3. Call-to-action
        4. Keywords naturally integrated
        
        Return optimized content.
        """
        
        response = self.llm.invoke([HumanMessage(content=prompt)])
        state['generated_content'] = response.content
        return state
    
    async def generate(self, profile: dict, request: dict) -> dict:
        """Generate content"""
        workflow = self.create_workflow()
        
        initial_state = ContentState(
            user_profile=profile,
            content_type=request.get('content_type', 'post'),
            topic=request.get('topic', ''),
            tone=request.get('tone', 'professional'),
            length=request.get('length', 'medium'),
            hashtags=request.get('hashtags', True),
            cta=request.get('with_call_to_action', True),
            generated_content='',
            hashtags_list=[],
        )
        
        result = workflow.invoke(initial_state)
        
        return {
            'content': result['generated_content'],
            'hashtags': result['hashtags_list'],
            'content_type': result['content_type'],
        }
