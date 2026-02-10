def top_n(items, n):
    """
    Return the top n items in an array, in desc order

    Args:
        items(array): list or array-like object
        n (int): number of items to return

    Returns:
        array: top n items in desc order

    Example:
        >>> top_n([1, 2, 3, 4, 5], 3)
        [5, 4, 3]
    """

    for i in range(n):  # Keep sorting until we have the top n items
        for j in range(len(items) - 1 - i):  # Compare adjacent items

            if (
                items[j] < items[j + 1]
            ):  # If the current item is less than the next item
                items[j], items[j + 1] = items[j + 1], items[j]  # Swap the items

    # get the top n items
    top_n_items = items[-n:]

    # return in desc order
    return top_n_items[::-1]
