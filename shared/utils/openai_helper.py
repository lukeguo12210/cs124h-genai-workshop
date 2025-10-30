"""
OpenAI API Helper Module
Provides simplified interface for OpenAI API calls with function calling support.
"""

import json
from typing import List, Dict, Any, Optional, Callable
from openai import OpenAI
from shared.config import Config


class OpenAIHelper:
    """
    Helper class for OpenAI API interactions.
    Handles chat completions, function calling, and error handling.
    """

    def __init__(
        self,
        api_key: Optional[str] = None,
        base_url: Optional[str] = None,
        model: Optional[str] = None,
        temperature: Optional[float] = None,
        max_tokens: Optional[int] = None
    ):
        """
        Initialize OpenAI helper.

        Args:
            api_key: OpenAI API key (defaults to Config.OPENAI_API_KEY)
            base_url: API base URL (defaults to Config.OPENAI_BASE_URL, None uses OpenAI default)
            model: Model to use (defaults to Config.OPENAI_MODEL)
            temperature: Temperature for generation (defaults to Config.TEMPERATURE)
            max_tokens: Max tokens to generate (defaults to Config.MAX_TOKENS)
        """
        # Prepare client kwargs
        client_kwargs = {"api_key": api_key or Config.OPENAI_API_KEY}

        # Add base_url if provided (supports ChatAnywhere and other proxies)
        custom_base_url = base_url or Config.OPENAI_BASE_URL
        if custom_base_url:
            client_kwargs["base_url"] = custom_base_url

        self.client = OpenAI(**client_kwargs)
        self.model = model or Config.OPENAI_MODEL
        self.temperature = temperature or Config.TEMPERATURE
        self.max_tokens = max_tokens or Config.MAX_TOKENS

    def chat_completion(
        self,
        messages: List[Dict[str, str]],
        functions: Optional[List[Dict[str, Any]]] = None,
        function_call: Optional[str] = "auto"
    ) -> Dict[str, Any]:
        """
        Make a chat completion request.

        Args:
            messages: List of message dictionaries with 'role' and 'content'
            functions: Optional list of function definitions for function calling
            function_call: How to handle function calls ("auto", "none", or specific function)

        Returns:
            Response dictionary from OpenAI API
        """
        try:
            params = {
                "model": self.model,
                "messages": messages,
                "temperature": self.temperature,
                "max_tokens": self.max_tokens
            }

            # Add function calling parameters if functions provided
            if functions:
                params["tools"] = [
                    {"type": "function", "function": func} for func in functions
                ]
                if function_call != "auto":
                    params["tool_choice"] = function_call

            response = self.client.chat.completions.create(**params)
            return response

        except Exception as e:
            print(f"Error in OpenAI API call: {e}")
            raise

    def execute_function_call(
        self,
        function_name: str,
        function_args: str,
        available_functions: Dict[str, Callable]
    ) -> Any:
        """
        Execute a function call requested by the model.

        Args:
            function_name: Name of the function to call
            function_args: JSON string of function arguments
            available_functions: Dictionary mapping function names to actual functions

        Returns:
            Result of the function execution
        """
        if function_name not in available_functions:
            return {"error": f"Function {function_name} not found"}

        try:
            # Parse function arguments
            args = json.loads(function_args)

            # Execute the function
            function_to_call = available_functions[function_name]
            result = function_to_call(**args)

            return result

        except json.JSONDecodeError as e:
            return {"error": f"Invalid JSON arguments: {e}"}
        except Exception as e:
            return {"error": f"Function execution error: {e}"}

    def run_conversation(
        self,
        messages: List[Dict[str, str]],
        functions: List[Dict[str, Any]],
        available_functions: Dict[str, Callable],
        max_iterations: int = 5
    ) -> tuple[str, List[Dict[str, str]]]:
        """
        Run a multi-turn conversation with function calling support.

        Args:
            messages: Initial conversation messages
            functions: List of function definitions
            available_functions: Dictionary of actual function implementations
            max_iterations: Maximum number of function calling iterations

        Returns:
            Tuple of (final_response, updated_messages)
        """
        current_messages = messages.copy()

        for iteration in range(max_iterations):
            # Get response from OpenAI
            response = self.chat_completion(
                messages=current_messages,
                functions=functions
            )

            message = response.choices[0].message

            # Check if we're done (no function call)
            if not message.tool_calls:
                return message.content, current_messages

            # Add assistant's message to history
            current_messages.append({
                "role": "assistant",
                "content": message.content or "",
                "tool_calls": [
                    {
                        "id": tool_call.id,
                        "type": "function",
                        "function": {
                            "name": tool_call.function.name,
                            "arguments": tool_call.function.arguments
                        }
                    }
                    for tool_call in message.tool_calls
                ]
            })

            # Execute each function call
            for tool_call in message.tool_calls:
                function_name = tool_call.function.name
                function_args = tool_call.function.arguments

                print(f"[Function Call] {function_name}({function_args})")

                # Execute the function
                function_result = self.execute_function_call(
                    function_name,
                    function_args,
                    available_functions
                )

                print(f"[Function Result] {function_result}")

                # Add function result to messages
                current_messages.append({
                    "role": "tool",
                    "tool_call_id": tool_call.id,
                    "content": json.dumps(function_result)
                })

        # Max iterations reached
        return "Maximum function call iterations reached.", current_messages


# Convenience function for simple chat
def simple_chat(prompt: str, system_message: Optional[str] = None) -> str:
    """
    Simple chat completion without function calling.

    Args:
        prompt: User prompt
        system_message: Optional system message

    Returns:
        Assistant's response
    """
    helper = OpenAIHelper()
    messages = []

    if system_message:
        messages.append({"role": "system", "content": system_message})

    messages.append({"role": "user", "content": prompt})

    response = helper.chat_completion(messages)
    return response.choices[0].message.content
