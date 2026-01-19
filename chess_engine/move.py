class Move:
    def __init__(self, start, end, piece, captured=0):
        self.start = start
        self.end = end
        self.piece = piece
        self.captured = captured

    def __eq__(self, other):
        return self.start == other.start and self.end == other.end

    def __repr__(self):
        return f"{self.start}->{self.end}"
