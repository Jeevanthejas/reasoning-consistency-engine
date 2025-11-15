"""Multi-API LLM client with fallback support."""

import time
from dataclasses import dataclass
import google.generativeai as genai
from groq import Groq
from src.config import settings

@dataclass
class LLMResponse:
    """Unified response from any LLM provider."""
    text: str
    model: str
    tokens_used: int
    latency_ms: float
    api_used: str

class GeminiClient:
    """Google Gemini API client."""
    
    def __init__(self):
        genai.configure(api_key=settings.GEMINI_API_KEY)
        self.model = genai.GenerativeModel("gemini-2.5-flash")
    
    async def generate(self, prompt: str, temperature: float = 0.7) -> LLMResponse:
        start = time.time()
        try:
            response = self.model.generate_content(
                prompt,
                generation_config=genai.types.GenerationConfig(
                    temperature=temperature,
                    max_output_tokens=1500
                )
            )
            latency = (time.time() - start) * 1000
            
            return LLMResponse(
                text=response.text,
                model="gemini-2.5-flash",
                tokens_used=len(response.text.split()),
                latency_ms=latency,
                api_used="Gemini"
            )
        except Exception as e:
            print(f"Gemini error: {e}")
            raise

class GroqClient:
    """Groq Cloud API client."""
    
    def __init__(self):
        self.client = Groq(api_key=settings.GROQ_API_KEY)
    
    async def generate(self, prompt: str, temperature: float = 0.7) -> LLMResponse:
        start = time.time()
        try:
            message = self.client.chat.completions.create(
                model="mixtral-8x7b-32768",
                messages=[{"role": "user", "content": prompt}],
                temperature=temperature,
                max_tokens=1500
            )
            latency = (time.time() - start) * 1000
            
            text = message.choices.message.content
            return LLMResponse(
                text=text,
                model="mixtral-8x7b-32768",
                tokens_used=len(text.split()),
                latency_ms=latency,
                api_used="Groq"
            )
        except Exception as e:
            print(f"Groq error: {e}")
            raise

class MultiAPIFallback:
    """Manage multiple APIs with automatic fallback."""
    
    def __init__(self):
        self.clients = {}
        self.priority_order = []
        
        try:
            self.clients["gemini"] = GeminiClient()
            self.priority_order.append("gemini")
        except:
            print("⚠️  Gemini not available")
        
        try:
            self.clients["groq"] = GroqClient()
            self.priority_order.append("groq")
        except:
            print("⚠️  Groq not available")
    
    async def generate_with_fallback(
        self,
        prompt: str,
        temperature: float = 0.7
    ) -> LLMResponse:
        """Try APIs in order, fallback on failure."""
        
        last_error = None
        for api_name in self.priority_order:
            try:
                response = await self.clients[api_name].generate(prompt, temperature)
                print(f"✅ Generated via {api_name}")
                return response
            except Exception as e:
                last_error = e
                print(f"❌ {api_name} failed: {e}")
                continue
        
        raise Exception(f"All APIs failed. Last error: {last_error}")
