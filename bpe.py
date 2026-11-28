def count_pairs(symbols):
    counts = {}

    for i in range(len(symbols) - 1):
        # Make a tuple from symbols[i] and symbols[i + 1].
        pair = (symbols[i], symbols[i+1])
        # Increase that pair's count by 1.
        counts[pair] = counts.get(pair, 0) + 1
        
        pass

    return counts

def merge_pair(symbols, pair, merged_symbol):
    merged_pairs = []
    i = 0

    while i < len(symbols):
        if i + 1 < len(symbols) and (symbols[i], symbols[i+1]) == pair:
            merged_pairs.append(merged_symbol)
            i+=2
        else:
            merged_pairs.append(symbols[i])
            i+=1
    return merged_pairs

def train_bpe(text, num_merges):
    symbols = list(text.encode("utf-8"))
    merges = {}

    for step in range(num_merges):
        counts = count_pairs(symbols)
        if not counts:
            break

        # Find the pair with the highest count.
        top_pair = max(counts, key=counts.get)

        # Give it the ID 256 + step and store it in merges.
        new_id = 256 + step
        merges[top_pair] = new_id

        # Replace symbols with the result of merge_pair(...).
        symbols = merge_pair(symbols, top_pair, new_id)

    return merges, symbols

def encode_bpe(text, merges):
    symbols = list(text.encode("utf-8"))

    for pair, token_id in merges.items():
        # Call merge_pair and save the returned list back into symbols.
        symbols = merge_pair(symbols, pair, token_id)
        pass

    return symbols

def decode_bpe(ids, merges):
    vocab = {i: bytes([i]) for i in range(256)}

    for (left, right), token_id in merges.items():
        # Concatenate the bytes for left and right.
        # Store the result in vocab under token_id.
        vocab[token_id] = vocab[left] + vocab[right]
        pass

    chunks = []
    for token_id in ids:
        # Look up the token's bytes and append them to chunks.
        chunks.append(vocab[token_id])
        pass

    return b"".join(chunks).decode("utf-8")



if __name__ == "__main__":
    merges, _ = train_bpe("abababab", 2)
    text = "ababa  ab"

    ids = encode_bpe(text, merges)
    decoded = decode_bpe(ids, merges)

    print(f"Original UTF-8 byte count: {len(text.encode('utf-8'))}")
    print(f"Token IDs: {ids}")
    print(f"Token count: {len(ids)}")
    print(f"Round trip successful: {decoded == text}")