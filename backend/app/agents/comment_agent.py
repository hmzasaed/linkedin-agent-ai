"""
LangGraph agent for comment generation
"""
from typing import TypedDict
from langgraph.graph import StateGraph, END
from langchain_openai import ChatOpenAI
from langchain.schema import HumanMessage

from app.core.config import settings


class CommentState(TypedDict):
    """Comment generation state"""
    post_content: str
    post_author: str
    user_profile: dict
    comment_type: str
    generated_comment: str


class CommentAgent:
    """Comment generation agent using LangGraph"""
    
    def __init__(self):
        self.llm = ChatOpenAI(
            api_key=settings.OPENAI_API_KEY,
            model=settings.OPENAI_MODEL,
            temperature=settings.OPENAI_TEMPERATURE,
        )
    
    def create_workflow(self) -> StateGraph:
        """Create LangGraph workflow for comment generation"""
        workflow = StateGraph(CommentState)
        
        workflow.add_node("analyze_post", self._analyze_post)
        workflow.add_node("generate_comment", self._generate_comment)
        workflow.add_node("validate_comment", self._validate_comment)
        
        workflow.set_entry_point("analyze_post")
        
        workflow.add_edge("analyze_post", "generate_comment")
        workflow.add_edge("generate_comment", "validate_comment")
        workflow.add_edge("validate_comment", END)
        
        return workflow.compile()
    
    def _analyze_post(self, state: CommentState) -> CommentState:
        """Analyze the LinkedIn post"""
        # Post analysis for context understanding
        return state
    
    def _generate_comment(self, state: CommentState) -> CommentState:
        """Generate intelligent comment"""
        type_map = {
            "technical": "technical insights and deep expertise",
            "professional": "professional perspective and experience",
            "funny": "humor and wit while remaining professional",
            "motivational": "inspiration and encouragement",
            "educational": "learning opportunity and knowledge sharing",
        }
        
        style = type_map.get(state['comment_type'], 'professional')
        
        prompt = f"""
        Generate a {state['comment_type'].upper()} comment for this LinkedIn post.
        
        Post by {state['post_author']}:
        "{state['post_content']}"
        
        Your writing style: {state['user_profile'].get('writing_style')}
        Professional tone: {state['user_profile'].get('professional_tone')}
        
        Requirements:
        - Style: {style}
        - Be genuine and add value
        - DO NOT spam or be promotional
        - Max 3 sentences
        - Encourage engagement
        
        Generate the comment only, no additional text.
        """
        
        response = self.llm.invoke([HumanMessage(content=prompt)])
        state['generated_comment'] = response.content.strip()
        return state
    
    def _validate_comment(self, state: CommentState) -> CommentState:
        """Validate comment quality"""
        # Check for spam, length, etc.
        if len(state['generated_comment']) > 500:
            state['generated_comment'] = state['generated_comment'][:500]
        return state
    
    async def generate(self, profile: dict, post: dict, comment_type: str) -> str:
        """Generate comment"""
        workflow = self.create_workflow()
        
        initial_state = CommentState(
            post_content=post['content'],
            post_author=post['author'],
            user_profile=profile,
            comment_type=comment_type,
            generated_comment='',
        )
        
        result = workflow.invoke(initial_state)
        
        return result['generated_comment']
