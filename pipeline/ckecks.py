def count_unreturned(rentals):
    """Number of rentals with no return_date."""
    return sum(1 for rental in rentals if not rental["return_date"])"