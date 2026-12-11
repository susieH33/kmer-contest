def count_kmers(text: str, k: int, counts: dict[str, int]) -> dict[str, int]:
    i = 0
    while i<len(text)-k+1:
        kmer = text[i:i+k]
        if kmer in counts:
            counts[kmer] += 1
        else:
            counts[kmer] = 1
        i += 1
    return counts