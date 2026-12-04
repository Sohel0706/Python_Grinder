def abc():
    """
    Even though return 1 is reached in try, 
    Python does not finalize the return value until after finally runs. 
    Since finally has return 4, it becomes the final result.

    Key rule to remember

    If finally contains a return, it always wins.
    """
    try:
        return 1
    except Exception:
        return 2
    else:
        return 3
    finally:
        return 4
        
print(abc())