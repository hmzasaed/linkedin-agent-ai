"""
LangGraph agent for message generation
"""
from typing import TypedDict
from langgraph.graph import StateGraph, END
from langchain_openai import ChatOpenAI
from langchain.schema import HumanMessage

from app.core.config import settings


class MessageState(TypedDict):
    """Message generation state"""
    sender_profile: dict
    recipient_profile: dict
    message_type: str
    context: str
    generated_message: str


class MessageAgent:
    """Message generation agent using LangGraph"""
    
    def __init__(self):
        self.llm = ChatOpenAI(
            api_key=settings.OPENAI_API_KEY,
            model=settings.OPENAI_MODEL,
            temperature=settings.OPENAI_TEMPERATURE,
        )
    
    def create_workflow(self) -> StateGraph:
        """Create LangGraph workflow for message generation"""
        workflow = StateGraph(MessageState)
        
        workflow.add_node("profile_matching", self._profile_matching)
        workflow.add_node("generate_message", self._generate_message)
        workflow.add_node("personalize", self._personalize)
        
        workflow.set_entry_point("profile_matching")
        
        workflow.add_edge("profile_matching", "generate_message")
        workflow.add_edge("generate_message", "personalize")
        workflow.add_edge("personalize", END)
        
        return workflow.compile()
    
    def _profile_matching(self, state: MessageState) -> MessageState:
        """Match sender and recipient profiles"""
        # Find common ground and personalization opportunities
        return state
    
    def _generate_message(self, state: MessageState) -> MessageState:
        """Generate personalized message"""
        templates = {
            "connection_request": "a warm connection request",
            "cold_outreach": "an engaging cold outreach",
            "recruiter": "a recruiter message for a potential candidate",
            "follow_up": "a follow-up message",
            "investor": "an investor pitch",
            "founder": "founder networking message",
            "sales": "a professional sales message",
            "thank_you": "a sincere thank-you message",
        }
        
        template = templates.get(state['message_type'], 'a professional message')
        
        prompt = f"""
        Write {template}.
        
        Sender Profile:
        - Name: {state['sender_profile'].get('name')}
        - Industry: {state['sender_profile'].get('industry')}
        - Writing Style: {state['sender_profile'].get('writing_style')}
        
        Recipient Profile:
        - Name: {state['recipient_profile'].get('name')}
        - Industry: {state['recipient_profile'].get('industry')}
        - Title: {state['recipient_profile'].get('title')}
        
        Context: {state['context']}
        
        Requirements:
        - Personalized and relevant
        - Professional yet warm
        - Maximum 150 words
        - Clear call-to-action
        - NO generic templates
        
        Generate the message body only.
        """
        
        response = self.llm.invoke([HumanMessage(content=prompt)])
        state['generated_message'] = response.content.strip()
        return state
    
    def _personalize(self, state: MessageState) -> MessageState:
        """Add final personalization touches"""
        # Enhance with specific details from recipient profile
        return state
    
    async def generate(
        self,
        sender_profile: dict,
        recipient_profile: dict,
        message_type: str,
        context: str = "",
    ) -> str:
        """Generate personalized message"""
        workflow = self.create_workflow()
        
        initial_state = MessageState(
            sender_profile=sender_profile,
            recipient_profile=recipient_profile,
            message_type=message_type,
            context=context,
            generated_message='',
        )
        
        result = workflow.invoke(initial_state)
        
        return result['generated_message']
