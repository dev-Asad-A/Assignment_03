import hashlib
import time


class Block:
    def __init__(self, index, data, previous_hash):
        self.index = index
        self.timestamp = time.time()
        self.data = data
        self.previous_hash = previous_hash
        self.hash = self.compute_hash()

    def compute_hash(self):
        block_string = str(self.index) + str(self.timestamp) + str(self.data) + str(self.previous_hash)
        return hashlib.sha256(block_string.encode()).hexdigest()



class Blockchain:
    def __init__(self):
        self.chain = [self.create_genesis_block()]

    def create_genesis_block(self):
        return Block(0, "Genesis Block", "0")

    def add_block(self, data):
        last_block = self.chain[-1]
        new_block = Block(len(self.chain), data, last_block.hash)
        self.chain.append(new_block)

    def display_chain(self):
        for block in self.chain:
            print(f"{block.index} | {block.data} | {block.hash[:8]} | prev: {block.previous_hash[:8]}")




my_blockchain = Blockchain()

my_blockchain.add_block("Block 1")
my_blockchain.add_block("Block 2")
my_blockchain.add_block("Block 3")
my_blockchain.add_block("Block 4")

print("=== ORIGINAL ===")
my_blockchain.display_chain()

print("\n=== AFTER CHANGE ===")


my_blockchain.chain[2].data = "Hacked"
my_blockchain.chain[2].hash = my_blockchain.chain[2].compute_hash()

my_blockchain.display_chain()