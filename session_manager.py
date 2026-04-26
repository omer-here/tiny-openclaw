# ./session_manager.py

import json
import time

class SessionManager:
    def __init__(self, redis_client):
        self.redis = redis_client

    # Find an existing session or create a new one 
    def get_or_create_session(self, client_id, channel):
        session_id = f"{channel}:{client_id}" 
        redis_key = f"session:{session_id}"

        # If it doesn't exist in Redis, create it
        if not self.redis.exists(redis_key):
            session_data = {
                "client_id": client_id,
                "channel": channel,
                "created_at": time.time(),
                "history": [],
            }
            self.redis.set(redis_key, json.dumps(session_data, default=str))

        return session_id

    # Append a message from user or LLM to the session history
    def add_message(self, session_id, message):
        redis_key = f"session:{session_id}"
        val = self.redis.get(redis_key)
        
        if val:
            session_data = json.loads(val)
            session_data["history"].append(message)
            self.redis.set(redis_key, json.dumps(session_data, default=str))

    # Return the full conversation history for a session to send to LLM as context on every turn 
    def get_history(self, session_id):
        redis_key = f"session:{session_id}"
        val = self.redis.get(redis_key)
        if val:
            return json.loads(val).get("history", [])
        return []