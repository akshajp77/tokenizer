def tokenize(text):
    tokens = []
    current_word = ""

    for char in text:
        # If char is a letter or digit, add it to current_word.
        # Otherwise, save and clear current_word if it contains anything.
        # Also save char as its own token if it isn't whitespace.
        if char.isalnum():
            current_word += char
        else:
            if current_word:
                tokens.append(current_word)
                current_word = ""
            if not char.isspace():
                tokens.append(char)
    if current_word:
        tokens.append(current_word)
        pass

    # Save any word still in current_word.
    return tokens


def build_vocab(tokens):
    vocab = {"<UNK>": 0}

    for token in tokens:
        # If token isn't in vocab, assign it the next ID.
        if token not in vocab:
            vocab[token] = len(vocab)
        pass
    return vocab

def encode(text, vocab):
    token_ids = []

    for token in tokenize(text):
        token_id = vocab.get(token, vocab["<UNK>"])
        token_ids.append(token_id)

    return token_ids

def decode(ids, vocab):
    id_to_token = {}

    for token, token_id in vocab.items():
        # Store token under token_id in the reverse dictionary.
        id_to_token[token_id] = token
        pass

    tokens = []
    for token_id in ids:
        # Look up token_id in id_to_token and append the result.
        tokens.append(id_to_token[token_id])
        pass

    return tokens       


vocab = build_vocab(tokenize("Hello, world!"))
ids = encode("Hello, Python!", vocab)

print(ids)
print(decode(ids, vocab))
