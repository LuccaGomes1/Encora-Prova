def getSubSets(A):  # # define the main function that computes all subsets of A
    """
    /**
    * The function below will generate all possible subsets (the power set) of an input set A.
    * - Obtain the input and coerce it to a Python set to remove duplicates.
    * - Ensure the set has at most 4 elements (as specified).
    * - Convert the set to a list to index elements deterministically.
    * - Iterate over all 2^n bitmasks; each bit selects whether an element is included.
    * - Build each subset as a temporary set, then convert to a frozenset so it can be stored in a set.
    * - Collect all frozensets in a result set to avoid duplicates.
    * - Return the result set (a set of frozensets).
    */
    """  # # docstring describing the algorithm in the requested bullet style
    base_set = set(A)  # # coerce input to a set to guarantee uniqueness
    n = len(base_set)  # # store number of unique elements
    if n > 4:  # # enforce the “at most 4 elements” rule
        raise ValueError("Input set must have at most 4 elements.")  # # raise error if rule is violated

    items = list(base_set)  # # convert to list so elements are indexable
    total_masks = 1 << n  # # compute 2^n (total number of subsets)

    result = set()  # # initialize the result as a set (will store frozensets)

    mask = 0  # # start iterating masks at 0 (empty subset)
    while mask < total_masks:  # # iterate through all bitmasks up to 2^n - 1
        subset = set()  # # start with an empty subset for this mask
        i = 0  # # start checking bits from index 0
        while i < n:  # # loop over each bit position
            if (mask & (1 << i)) != 0:  # # if bit i is set, include items[i]
                subset.add(items[i])  # # add the selected element to the subset
            i += 1  # # move to the next bit position
        result.add(frozenset(subset))  # # freeze subset and add to result set
        mask += 1  # # move to the next mask

    return result  # # return the set of all subsets (each subset is a frozenset)


def power_set_as_lists(A):  # # helper to present the power set as a list of lists (for display)
    """
    /**
    * The function below will convert the set-of-frozensets returned by getSubSets into lists.
    * - Call getSubSets(A) to compute all subsets.
    * - Convert each frozenset into a sorted list (for readable output).
    * - Sort the resulting list-of-lists by decreasing size, then lexicographically for stability.
    * - Return the ordered list-of-lists to match the sample output style.
    */
    """  # # docstring explaining the helper’s steps
    subsets = getSubSets(A)  # # compute the set of subsets (frozensets)
    as_lists = []  # # prepare an array to hold list-form subsets
    for s in subsets:  # # iterate over each subset
        as_lists.append(sorted(list(s)))  # # convert frozenset to list and sort it
    # # sort primarily by size descending, secondarily lexicographically
    as_lists.sort(key=lambda lst: (-len(lst), lst))  # # in-place sort by the chosen key
    return as_lists  # # return the formatted list-of-lists


# -------------------------
# Example usage 
# -------------------------

if __name__ == "__main__":  # # only run this block when executed as a script
    A = {1, 2, 3}  # # define input set like the example
    pretty = power_set_as_lists(A)  # # compute and format the power set as lists
    print(pretty)  # # print: [[1, 2, 3], [1, 2], [1, 3], [2, 3], [1], [2], [3], []]
