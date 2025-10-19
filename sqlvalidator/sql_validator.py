from typing import List

from sqlvalidator.grammar.lexer import ParsingError, SQLStatementParser
from sqlvalidator.grammar.tokeniser import to_tokens


class SQLQuery:

    def __init__(self, sql: str):
        """TODO: Implement this function"""
        pass

    def is_valid(self) ->bool:
        """TODO: Implement this function"""
        pass

    def _validate(self):
        """TODO: Implement this function"""
        pass


def parse(sql: str) -> SQLQuery:
    query = SQLQuery(sql)
    return query
