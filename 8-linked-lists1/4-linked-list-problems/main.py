# Linked List Problems - Python Example
class Node:
    def __init__(self, data):
        self.data = data
        self.next = None

# Reverse a list
def reverse_list(head):
    prev, curr = None, head
    while curr:
        nxt = curr.next
        curr.next = prev
        prev = curr
        curr = nxt
    return prev

# Usage
head = Node(1)
head.next = Node(2)
head.next.next = Node(3)

reversed_head = reverse_list(head)
current = reversed_head
while current:
    print(current.data)
    current = current.next

# Merge k sorted lists
def merge_k_lists(lists):
    # 1. Collect all data from all the input lists into a single list.
    all_node_data = []
    for head_node in lists:
        current = head_node
        while current:
            all_node_data.append(current.data)
            current = current.next

    # 2. Sort the collected data.
    all_node_data.sort()

    # 3. Build a new, sorted linked list from the data.
    dummy_head = Node(0) # A temporary node to start the list.
    current_new = dummy_head
    for data in all_node_data:
        current_new.next = Node(data)
        current_new = current_new.next
    
    merged_head = dummy_head.next # The actual head of our new list.
    return merged_head

# Usage
list1 = Node(1)
list1.next = Node(4)
list1.next.next = Node(5)

list2 = Node(1)
list2.next = Node(3)
list2.next.next = Node(4)

list3 = Node(2)
list3.next = Node(6)

merged_head = merge_k_lists([list1, list2, list3])
print(merged_head.data)
print(merged_head.next.data)
print(merged_head.next.next.data)
print(merged_head.next.next.next.data)
print(merged_head.next.next.next.next.data)
print(merged_head.next.next.next.next.next.data)
print(merged_head.next.next.next.next.next.next.data)
