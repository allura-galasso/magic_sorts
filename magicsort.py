import math
from enum import Enum

INVERSION_BOUND = 10  # pre-defined constant; independent of list input sizes

class MagicCase(Enum):

    """Enumeration for tracking which case we want to use in magicsort"""

    GENERAL = 0
    SORTED = 1 
    CONSTANT_INVERSIONS = 2 
    REVERSE_SORTED = 3 

def linear_scan(L):

    """check how many inversions are in the list"""

    num_inversions = 0
    n = len(L)

    for i in range(n-1):
        if L[i] > L[i+1]:
            num_inversions += 1

    if num_inversions == 0:
        return MagicCase.SORTED  
    elif num_inversions == n-1:
        return MagicCase.REVERSE_SORTED
    elif num_inversions <= INVERSION_BOUND:
        return MagicCase.CONSTANT_INVERSIONS
    else:
        return MagicCase.GENERAL
    

def reverse_list(L, alg_set=None):

    """reverse the list"""

    n = len(L)

    for i in range(n//2):
        L[i], L[n-i-1] = L[n-i-1], L[i]
    
    if alg_set is not None:
        alg_set.add("reverse_list")
    return L

def magic_insertionsort(L, left, right, alg_set=None):

    """Sorts L in-place using insertion sort"""

    if right is None:
        right = len(L)
    
    if left is None:
        left = 0

    if alg_set is not None:
        alg_set.add("magic_insertionsort")

    if left < 0 or right > len(L) or left >= right:
        return L
    
    for i in range(left, right):
        j = i
        while j > left and L[j] < L[j-1]:
            L[j], L[j-1] = L[j-1], L[j]
            j -= 1

    return L

def magic_mergesort(L, left= None, right= None, alg_set=None):

    '''Sorts L in-place using mergesort'''

    if left is None:
        left = 0

    if right is None:
        right = len(L)

    if alg_set is not None:
        alg_set.add("magic_mergesort")

    if len(L) <= 20: # if the list is small enough, use insertion sort
        magic_insertionsort(L, left, right, alg_set)
        return L

    if len(L) < 2:
        return L
    
    sublist = L[left:right]

    mid = len(sublist) // 2

    left1 = sublist[:mid]
    right1 = sublist[mid:]
    
    if len(left1) > 1:
        magic_mergesort(left1, None, None, alg_set)
    if len(right1) > 1:
        magic_mergesort(right1, None, None, alg_set)

    i = j = 0

    while i < len(left1) or j < len(right1):
        if j == len(right1) or (i < len(left1) and left1[i] < right1[j]):
            sublist[i+j] = left1[i]
            i += 1
        else:
            sublist[i+j] = right1[j]
            j += 1
    
    for i in range(len(sublist)):
        L[left+i] = sublist[i]

    
    return L
    

def magic_quicksort(L, left, right, depth=0, alg_set=None):
    
    """Sorts L in-place using quicksort"""

    if left is None:
        left = 0
    
    if right is None:
        right = len(L)

    if alg_set is not None:
        alg_set.add("magic_quicksort") # add to the set of algorithms used

    if len(L) != 0:
        best_d = math.log2(len(L))+1

    if len(L[left:right]) <= 20:
        magic_insertionsort(L, left, right)
        return L

    if right - left < 2:
        return L
    
    if depth >= best_d * 3:
        magic_mergesort(L, left, right, alg_set)
        return L
    
    pivot = right - 1
    i = left
    j = pivot - 1

    while i < j:
        while L[i] < L[pivot]:
            i += 1
        while i < j and L[j] >= L[pivot]:
            j -= 1
        if i < j:
            L[i], L[j] = L[j], L[i]
    
    if L[pivot] <= L[i]:
        L[pivot], L[i] = L[i], L[pivot]
        pivot = i
    
    magic_quicksort(L, left, pivot, depth+1, alg_set)
    magic_quicksort(L, pivot+1, right, depth+1, alg_set)

    return L



def magicsort(L):
    """chooses best alg set for sorting L"""
    
    case = linear_scan(L)
    alg_set = set()

    if case == MagicCase.SORTED:
        L = L
    elif case == MagicCase.REVERSE_SORTED:
        reverse_list(L, alg_set)
    elif case == MagicCase.CONSTANT_INVERSIONS:
        magic_insertionsort(L, None, None, alg_set)
    else:
        magic_quicksort(L, 0, len(L), 0, alg_set)
    
    return alg_set


L = [5, 3, 4, 2, 1]
magic_mergesort(L, 0, 5)
L = [5, 3, 4, 2, 1]
magic_quicksort(L, 0, 5)
