import re

class FixedLengthChunker:
    def __init__(self, text: str, chunk_size:int, chunk_overlap : int):
        self.text = text
        self.chunk_size = chunk_size
        self.chunk_overlap = chunk_overlap

    def get_chunks(self):
        words_list = re.split(r"\s+", self.text)
        step = self.chunk_size-self.chunk_overlap
        chunks = []
        start = 0
        while start<len(words_list):
            chunks.append(words_list[start:start+self.chunk_size])
            start +=step
        return(chunks)
