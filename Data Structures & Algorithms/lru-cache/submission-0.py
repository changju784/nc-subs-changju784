"""
Input: capacity
Output: 2 functionality get / put 
get -> return value given key, if not return -1 
put -> record new key value pair 
Least recently used 
Doubly Linked list with hashmap 
hashmap key - key, value - linked list node 
MFU               LRU 
1 <-> 3 <-> 5 <-> 2 capacity = 4 
put -> 

"""
from collections import deque
class ListNode:
    def __init__(self, key=0, value=0):
        self.key = key
        self.val = value
        self.next = None
        self.prev = None
        
class LRUCache:
    def __init__(self, capacity: int):
        self.capacity = capacity 
        self.cache = {} 
        self.head = ListNode()  
        self.tail = ListNode() 
        self.head.next = self.tail 
        self.tail.prev = self.head 
        

    def get(self, key: int) -> int:
        """
        get the node value from hashmap, if not exist return -1  
        """
        if key not in self.cache: 
            return -1 
        node = self.cache[key]
        self.remove(node)
        self.add_to_tail(node)
        return node.val 
        

    def put(self, key: int, value: int) -> None:
        """
        1. update the key in the hashmap 
        2. If key not exist 
            place it before tail (Most recently used)
            if hashmap exceeds capacity 
                remove head.next  
        3. If key exists 
            remove corresponding key 
            add it before tail 
        """
        new_node = ListNode(key, value)
        if key not in self.cache: 
            self.add_to_tail(new_node)
            self.cache[key] = new_node 
            if len(self.cache) > self.capacity: 
                lru = self.head.next
                self.remove(self.head.next)
                del self.cache[lru.key]

        else: 
            node = self.cache[key]
            node.val = value
            self.remove(node)
            self.add_to_tail(node)
        return 

    def remove(self, node: ListNode) -> None: 
        prev = node.prev 
        next_node = node.next
        prev.next = node.next
        next_node.prev = prev  
        return 
    
    def add_to_tail(self, node: ListNode) -> None: 
        tail_prev = self.tail.prev
        tail_prev.next = node 
        node.next = self.tail
        self.tail.prev = node 
        node.prev = tail_prev 
        return 
        

        
