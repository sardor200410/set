def butun_sonlarni_ajratish(qiymatlar):
    """Tuple ichidagi faqat butun sonlardan yangi tuple yaratadi."""
    return tuple(qiymat for qiymat in qiymatlar if type(qiymat) is int)
