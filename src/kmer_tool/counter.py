def count_kmers(text: str, k: int) -> dict[str, int]:
   def count_kmers(text: str, k: int) -> dict[str, int]:
    i = 0
    counts = {}
    while i<len(text)-k+1:
        kmer = text[i:i+k]
        if kmer in counts:
            counts[kmer] += 1
        else:
            counts[kmer] = 1
        i += 1
    return counts
        


def convertKmer(kmer: str) -> int:
    converted = 0
    for x in kmer:
        if x == "A":
            converted = converted + "00"
        elif x == "T":
            converted = converted + "01"
        elif x == "C":
            converted = converted + "10"
        elif x == "G":
            converted = converted + "11"
    return int(converted, 2)

def unconvertKmer(kmer: int, k: int) -> str:
    unconverted = ""
    kmerBinaryString = f"{kmer:b}"
    i = 0
    while i<k:
        #work backwards thru the binary string to avoid leading 0s i thinkk
        if kmerBinaryString[-i-1:-i] == "00":
            unconverted = unconverted + "A"
        elif kmerBinaryString[-i-1:-i] == "01":
            unconverted = unconverted + "T"
        elif kmerBinaryString[-i-1:-i] == "10":
            unconverted = unconverted + "C"
        elif kmerBinaryString[-i-1:-i] == "11":
            unconverted = unconverted + "G"
