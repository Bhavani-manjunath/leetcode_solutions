class Solution(object):
    def copyRandomList(self, head):
        if not head:
            return None
            
        clones = {}
        
        curr = head
        while curr:
            clones[curr] = Node(curr.val)
            curr = curr.next
            
        curr = head
        while curr:
            clones[curr].next = clones.get(curr.next)
            clones[curr].random = clones.get(curr.random)
            curr = curr.next
            
        return clones[head]
