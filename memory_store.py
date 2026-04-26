# ./memory_store.py

import json

# Key-value store backed by Redis
class Memory:
    def __init__(self, redis_client):
        self.redis = redis_client

    # Set a key-value pair
    def set(self, key, value):
        # We store values as JSON strings so complex structures are preserved
        self.redis.set(f"memory:{key}", json.dumps(value, default=str))

    # Get a value by key
    def get(self, key):
        val = self.redis.get(f"memory:{key}")
        if val:
            return json.loads(val)
        return None

    # Get all keys
    def keys(self):
        # Scan for all keys starting with "memory:"
        raw_keys = self.redis.keys("memory:*")
        # Strip the "memory:" prefix
        return [k.decode('utf-8').split("memory:", 1)[1] for k in raw_keys]

