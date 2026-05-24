# Part 1: Implement a singly linked list with the following functionalities:
class Node:
    def __init__(self, data):
        self.data = data
        self.next = None


class LinkedList:
    def __init__(self):
        self.head = None


    def append(self, data):
        new_node = Node(data)

        if not self.head:
            self.head = new_node
            return

        current = self.head

        while current.next:
            current = current.next

        current.next = new_node


    def print_list(self):
        current = self.head

        while current:
            print(current.data, end=" -> ")
            current = current.next

        print("None")


    def reverse(self):
        prev = None
        current = self.head

        while current:
            next_node = current.next
            current.next = prev

            prev = current
            current = next_node

        self.head = prev


    def get_middle(self, head):

        if not head:
            return head

        slow = head
        fast = head

        while fast.next and fast.next.next:
            slow = slow.next
            fast = fast.next.next

        return slow


    def sorted_merge(self, left, right):

        if not left:
            return right

        if not right:
            return left

        if left.data <= right.data:
            result = left
            result.next = self.sorted_merge(left.next, right)
        else:
            result = right
            result.next = self.sorted_merge(left, right.next)

        return result


    def merge_sort(self, head):

        if not head or not head.next:
            return head

        middle = self.get_middle(head)

        next_to_middle = middle.next
        middle.next = None

        left = self.merge_sort(head)
        right = self.merge_sort(next_to_middle)

        sorted_list = self.sorted_merge(left, right)

        return sorted_list

# Part 2: Implement a function to merge two sorted linked lists into a single sorted linked list.
def merge_two_sorted_lists(list1, list2):

    dummy = Node(0)
    tail = dummy

    while list1 and list2:

        if list1.data < list2.data:
            tail.next = list1
            list1 = list1.next
        else:
            tail.next = list2
            list2 = list2.next

        tail = tail.next

    if list1:
        tail.next = list1

    if list2:
        tail.next = list2

    return dummy.next

# TEST

ll = LinkedList()

ll.append(4)
ll.append(2)
ll.append(1)
ll.append(5)
ll.append(3)
ll.append(8)
ll.append(6)
ll.append(0)

print("Original list:")
ll.print_list()


# Reverse
ll.reverse()

print("\nReversed list:")
ll.print_list()


# Sort
ll.head = ll.merge_sort(ll.head)

print("\nSorted list:")
ll.print_list()


# Merge two sorted lists
list1 = LinkedList()
list2 = LinkedList()

list1.append(1)
list1.append(3)
list1.append(5)

list2.append(2)
list2.append(4)
list2.append(6)

merged_head = merge_two_sorted_lists(list1.head, list2.head)

print("\nMerged sorted lists:")

current = merged_head

while current:
    print(current.data, end=" -> ")
    current = current.next

print("None")