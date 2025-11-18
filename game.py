# game.py

from board import Board

class Game:
    def __init__(self):
        self.board = Board()
        self.current = 'b'
        self.winner = None

    def switch_player(self):
        self.current = 'r' if self.current == 'b' else 'b'

    def parse_coord(self, token):
        token = token.strip().lower()
        col = ord(token[0]) - ord('a')
        row = int(token[1])
        return 8 - row, col

    def coord_to_str(self, r, c):
        return chr(ord('a') + c) + str(8 - r)

    def validate_and_apply_move_sequence(self, tokens):
        coords = [self.parse_coord(t) for t in tokens]
        fr, fc = coords[0]
        brd = self.board
        piece = brd.get(fr, fc)

        must_capture = brd.has_any_capture(self.current)
        tmp = brd.clone()

        cur_r, cur_c = fr, fc
        did_capture = False

        for tr, tc in coords[1:]:
            dr, dc = tr - cur_r, tc - cur_c
            if abs(dr) == 2 and abs(dc) == 2:
                tmp.perform_capture(cur_r, cur_c, tr, tc)
                did_capture = True
            elif abs(dr) == 1 and abs(dc) == 1 and not must_capture:
                tmp.move_piece(cur_r, cur_c, tr, tc)
            else:
                raise ValueError("Illegal move")
            cur_r, cur_c = tr, tc

        if must_capture and not did_capture:
            raise ValueError("You must capture")

        if did_capture and tmp.piece_has_capture(cur_r, cur_c):
            raise ValueError("You must continue capturing")

        self.board = tmp
        self.switch_player()

        if not self.board.any_moves_for(self.current):
            self.winner = 'r' if self.current == 'b' else 'b'

    def status(self):
        return {"current": self.current, "winner": self.winner}
