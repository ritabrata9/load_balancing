# !Problem: Implement Consistent Hashing from Scratch

# *Initial setup
# - Hash space: M= 2^32 
# - Hash function: SHA-256
# - Convert the SHA-256 digest into an integer, then take modulo (2^32).
# - Initially, there are 3 servers: Redis-A, Redis-B, Redis-C.

#* Requirements
# 1. Initialize the ring
#    - Create an empty hash ring.
#    - Maintain a mapping between hash positions and server names.
# 2. Add server
#    - Hash the server name.
#    - Place it at the corresponding position on the ring.
# 3. Sort ring
#    - Maintain server positions in ascending order.
# 4. Get server
#    - Given a cache key (e.g. post:101), calculate its hash position.
#    - Find the first server position greater than or equal to the key position.
#    - If none exists, wrap around to the first server.
# 5. Remove server
#    - Remove a server from the ring.

# Expected interface

# class ConsistentHashing:

#     def __init__(self):
#         pass

#     def add_server(self, server):
#         pass

#     def remove_server(self, server):
#         pass

#     def get_server(self, key):
#         pass


# *Method calls:=
# ring = ConsistentHashing()

# ring.add_server("Redis-A")
# ring.add_server("Redis-B")
# ring.add_server("Redis-C")

# print(ring.get_server("post:101"))
# print(ring.get_server("post:102"))
# print(ring.get_server("user:201"))

# ring.add_server("Redis-D")

# print(ring.get_server("post:101"))

# ring.remove_server("Redis-B")



import hashlib, bisect

class ConsistentHashing:

    def __init__(self):
        self.ring = []
        self.nodes = {}
        self.M = 2**32

    def get_hash(self, value):
        hash_int = int.from_bytes(hashlib.sha256(value.encode("utf-8")).digest(), "big")
        return hash_int % self.M

    def add_server(self, server):
        pos = self.get_hash(server)
        bisect.insort(self.ring, pos)
        self.nodes[pos] = server
        

    def remove_server(self, server):
        pos = self.get_hash(server)
        if pos not in self.nodes:
            return False
        self.nodes.pop(pos)
        idx = bisect.bisect_left(self.ring, pos)
        idx = idx % len(self.ring)

        if idx < len(self.ring) and self.ring[idx] == pos:
            del self.ring[idx]
            return True
        return False


    def get_server(self, key):
        if not self.ring:
            return None

        key_pos = self.get_hash(key)
        idx = bisect.bisect_left(self.ring, key_pos)

        idx %= len(self.ring)

        return self.nodes[self.ring[idx]]



ring = ConsistentHashing()

ring.add_server("Redis-A")
ring.add_server("Redis-B")
ring.add_server("Redis-C")

print(ring.get_server("post:101"))
print(ring.get_server("post:102"))
print(ring.get_server("user:201"))

ring.add_server("Redis-D")

print(ring.get_server("post:101"))

ring.remove_server("Redis-B")