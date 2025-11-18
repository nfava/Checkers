# board.py

from copy import deepcopy

class Piece:
    def __init__(self, color, king=False):
        assert color in ("r", "b")
        self.color = color
        self.king = king

    def __repr__(self):
        return self.color.upper() if self.king else self.color


class Board:
    SIZE = 8

    def __init__(self):
        self.grid = [[None for _ in range(Board.SIZE)] for _ in range(Board.SIZE)]
        self.setup()

    def setup(self):
        for r in range(3):
            for c in range(Board.SIZE):
                if (r + c) % 2 == 1:
                    self.grid[r][c] = Piece('b')
        for r in range(5, 8):
            for c in range(Board.SIZE):
                if (r + c) % 2 == 1:
                    self.grid[r][c] = Piece('r')

    def in_bounds(self, r, c):
        return 0 <= r < Board.SIZE and 0 <= c < Board.SIZE

    def get(self, r, c):
        if not self.in_bounds(r, c):
            return None
        return self.grid[r][c]

    def set(self, r, c, piece):
        self.grid[r][c] = piece

    def remove(self, r, c):
        self.grid[r][c] = None

    def move_piece(self, from_r, from_c, to_r, to_c):
        piece = self.get(from_r, from_c)
        self.set(to_r, to_c, piece)
        self.remove(from_r, from_c)
        if (piece.color == 'r' and to_r == 0) or (piece.color == 'b' and to_r == Board.SIZE - 1):
            piece.king = True

    def clone(self):
        return deepcopy(self)

    def display(self):
        cols = "  " + " ".join([chr(ord("a") + i) for i in range(Board.SIZE)])
        print(cols)
        for r in range(Board.SIZE):
            row = str(Board.SIZE - r) + " "
            for c in range(Board.SIZE):
                piece = self.grid[r][c]
                if piece:
                    row += repr(piece) + " "
                else:
                    row += ". " if (r + c) % 2 == 1 else "  "
            print(row + str(Board.SIZE - r))
        print(cols)

    def directions_for(self, piece):
        if piece.king:
            return [(-1, -1), (-1, 1), (1, -1), (1, 1)]
        return [(-1, -1), (-1, 1)] if piece.color == 'r' else [(1, -1), (1, 1)]

    def _single_step_moves(self, r, c):
        piece = self.get(r, c)
        moves = []
        for dr, dc in self.directions_for(piece):
            nr, nc = r + dr, c + dc
            if self.in_bounds(nr, nc) and self.get(nr, nc) is None:
                moves.append(((r, c), (nr, nc)))
        return moves

    def _capture_moves_from(self, r, c):
        piece = self.get(r, c)
        captures = []
        for dr, dc in self.directions_for(piece):
            midr, midc = r + dr, c + dc
            landr, landc = r + 2 * dr, c + 2 * dc
            if (
                self.in_bounds(midr, midc) and
                self.in_bounds(landr, landc) and
                self.get(midr, midc) and
                self.get(midr, midc).color != piece.color and
                self.get(landr, landc) is None
            ):
                captures.append(((r, c), (landr, landc), (midr, midc)))
        return captures

    def has_any_capture(self, color):
        for r in range(Board.SIZE):
            for c in range(Board.SIZE):
                if self.get(r, c) and self.get(r, c).color == color:
                    if self._capture_moves_from(r, c):
                        return True
        return False

    def all_valid_moves(self, color):
        captures = []
        simple = []
        for r in range(Board.SIZE):
            for c in range(Board.SIZE):
                piece = self.get(r, c)
                if piece and piece.color == color:
                    caps = self._capture_moves_from(r, c)
                    captures.extend(caps)
                    if not caps:
                        simple.extend(self._single_step_moves(r, c))
        return captures if captures else simple

    def perform_capture(self, from_r, from_c, land_r, land_c):
        dr = land_r - from_r
        dc = land_c - from_c
        midr = from_r + dr // 2
        midc = from_c + dc // 2
        self.move_piece(from_r, from_c, land_r, land_c)
        self.remove(midr, midc)

    def piece_has_capture(self, r, c):
        return bool(self._capture_moves_from(r, c))

    def any_moves_for(self, color):
        return bool(self.all_valid_moves(color))
