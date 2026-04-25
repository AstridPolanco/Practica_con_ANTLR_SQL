# Generated from c:/Users/HP BLUE/Desktop/Tareas/Tarea/Query.g4/Query.g4 by ANTLR 4.13.1
# encoding: utf-8
from antlr4 import *
from io import StringIO
import sys
if sys.version_info[1] > 5:
	from typing import TextIO
else:
	from typing.io import TextIO

def serializedATN():
    return [
        4,1,15,90,2,0,7,0,2,1,7,1,2,2,7,2,2,3,7,3,2,4,7,4,1,0,1,0,1,0,1,
        1,1,1,1,1,1,1,1,1,3,1,19,8,1,1,1,1,1,1,1,1,1,3,1,25,8,1,5,1,27,8,
        1,10,1,12,1,30,9,1,3,1,32,8,1,1,1,1,1,1,1,1,1,3,1,38,8,1,1,1,1,1,
        1,1,1,1,3,1,44,8,1,5,1,46,8,1,10,1,12,1,49,9,1,1,1,3,1,52,8,1,1,
        1,3,1,55,8,1,1,2,1,2,1,2,1,2,1,2,3,2,62,8,2,1,2,1,2,1,2,1,3,1,3,
        1,3,1,3,5,3,71,8,3,10,3,12,3,74,9,3,1,4,1,4,1,4,1,4,3,4,80,8,4,1,
        4,1,4,1,4,1,4,1,4,1,4,3,4,88,8,4,1,4,0,0,5,0,2,4,6,8,0,0,98,0,10,
        1,0,0,0,2,13,1,0,0,0,4,56,1,0,0,0,6,66,1,0,0,0,8,79,1,0,0,0,10,11,
        3,2,1,0,11,12,5,0,0,1,12,1,1,0,0,0,13,31,5,4,0,0,14,32,5,1,0,0,15,
        18,5,13,0,0,16,17,5,7,0,0,17,19,5,13,0,0,18,16,1,0,0,0,18,19,1,0,
        0,0,19,28,1,0,0,0,20,21,5,2,0,0,21,24,5,13,0,0,22,23,5,7,0,0,23,
        25,5,13,0,0,24,22,1,0,0,0,24,25,1,0,0,0,25,27,1,0,0,0,26,20,1,0,
        0,0,27,30,1,0,0,0,28,26,1,0,0,0,28,29,1,0,0,0,29,32,1,0,0,0,30,28,
        1,0,0,0,31,14,1,0,0,0,31,15,1,0,0,0,32,33,1,0,0,0,33,34,5,5,0,0,
        34,37,5,13,0,0,35,36,5,7,0,0,36,38,5,13,0,0,37,35,1,0,0,0,37,38,
        1,0,0,0,38,47,1,0,0,0,39,40,5,2,0,0,40,43,5,13,0,0,41,42,5,7,0,0,
        42,44,5,13,0,0,43,41,1,0,0,0,43,44,1,0,0,0,44,46,1,0,0,0,45,39,1,
        0,0,0,46,49,1,0,0,0,47,45,1,0,0,0,47,48,1,0,0,0,48,51,1,0,0,0,49,
        47,1,0,0,0,50,52,3,4,2,0,51,50,1,0,0,0,51,52,1,0,0,0,52,54,1,0,0,
        0,53,55,3,6,3,0,54,53,1,0,0,0,54,55,1,0,0,0,55,3,1,0,0,0,56,57,5,
        9,0,0,57,58,5,8,0,0,58,61,5,13,0,0,59,60,5,7,0,0,60,62,5,13,0,0,
        61,59,1,0,0,0,61,62,1,0,0,0,62,63,1,0,0,0,63,64,5,10,0,0,64,65,3,
        8,4,0,65,5,1,0,0,0,66,67,5,6,0,0,67,72,3,8,4,0,68,69,5,11,0,0,69,
        71,3,8,4,0,70,68,1,0,0,0,71,74,1,0,0,0,72,70,1,0,0,0,72,73,1,0,0,
        0,73,7,1,0,0,0,74,72,1,0,0,0,75,80,5,13,0,0,76,77,5,13,0,0,77,78,
        5,3,0,0,78,80,5,13,0,0,79,75,1,0,0,0,79,76,1,0,0,0,80,81,1,0,0,0,
        81,87,5,12,0,0,82,88,5,13,0,0,83,84,5,13,0,0,84,85,5,3,0,0,85,88,
        5,13,0,0,86,88,5,14,0,0,87,82,1,0,0,0,87,83,1,0,0,0,87,86,1,0,0,
        0,88,9,1,0,0,0,13,18,24,28,31,37,43,47,51,54,61,72,79,87
    ]

class QueryParser ( Parser ):

    grammarFileName = "Query.g4"

    atn = ATNDeserializer().deserialize(serializedATN())

    decisionsToDFA = [ DFA(ds, i) for i, ds in enumerate(atn.decisionToState) ]

    sharedContextCache = PredictionContextCache()

    literalNames = [ "<INVALID>", "'*'", "','", "'.'" ]

    symbolicNames = [ "<INVALID>", "<INVALID>", "<INVALID>", "<INVALID>", 
                      "SELECT", "FROM", "WHERE", "AS", "JOIN", "INNER", 
                      "ON", "LOGICO", "OPERADOR", "ID", "INT", "WS" ]

    RULE_start = 0
    RULE_select = 1
    RULE_join_part = 2
    RULE_where_part = 3
    RULE_condicion = 4

    ruleNames =  [ "start", "select", "join_part", "where_part", "condicion" ]

    EOF = Token.EOF
    T__0=1
    T__1=2
    T__2=3
    SELECT=4
    FROM=5
    WHERE=6
    AS=7
    JOIN=8
    INNER=9
    ON=10
    LOGICO=11
    OPERADOR=12
    ID=13
    INT=14
    WS=15

    def __init__(self, input:TokenStream, output:TextIO = sys.stdout):
        super().__init__(input, output)
        self.checkVersion("4.13.1")
        self._interp = ParserATNSimulator(self, self.atn, self.decisionsToDFA, self.sharedContextCache)
        self._predicates = None




    class StartContext(ParserRuleContext):
        __slots__ = 'parser'

        def __init__(self, parser, parent:ParserRuleContext=None, invokingState:int=-1):
            super().__init__(parent, invokingState)
            self.parser = parser

        def select(self):
            return self.getTypedRuleContext(QueryParser.SelectContext,0)


        def EOF(self):
            return self.getToken(QueryParser.EOF, 0)

        def getRuleIndex(self):
            return QueryParser.RULE_start

        def enterRule(self, listener:ParseTreeListener):
            if hasattr( listener, "enterStart" ):
                listener.enterStart(self)

        def exitRule(self, listener:ParseTreeListener):
            if hasattr( listener, "exitStart" ):
                listener.exitStart(self)

        def accept(self, visitor:ParseTreeVisitor):
            if hasattr( visitor, "visitStart" ):
                return visitor.visitStart(self)
            else:
                return visitor.visitChildren(self)




    def start(self):

        localctx = QueryParser.StartContext(self, self._ctx, self.state)
        self.enterRule(localctx, 0, self.RULE_start)
        try:
            self.enterOuterAlt(localctx, 1)
            self.state = 10
            self.select()
            self.state = 11
            self.match(QueryParser.EOF)
        except RecognitionException as re:
            localctx.exception = re
            self._errHandler.reportError(self, re)
            self._errHandler.recover(self, re)
        finally:
            self.exitRule()
        return localctx


    class SelectContext(ParserRuleContext):
        __slots__ = 'parser'

        def __init__(self, parser, parent:ParserRuleContext=None, invokingState:int=-1):
            super().__init__(parent, invokingState)
            self.parser = parser

        def SELECT(self):
            return self.getToken(QueryParser.SELECT, 0)

        def FROM(self):
            return self.getToken(QueryParser.FROM, 0)

        def ID(self, i:int=None):
            if i is None:
                return self.getTokens(QueryParser.ID)
            else:
                return self.getToken(QueryParser.ID, i)

        def AS(self, i:int=None):
            if i is None:
                return self.getTokens(QueryParser.AS)
            else:
                return self.getToken(QueryParser.AS, i)

        def join_part(self):
            return self.getTypedRuleContext(QueryParser.Join_partContext,0)


        def where_part(self):
            return self.getTypedRuleContext(QueryParser.Where_partContext,0)


        def getRuleIndex(self):
            return QueryParser.RULE_select

        def enterRule(self, listener:ParseTreeListener):
            if hasattr( listener, "enterSelect" ):
                listener.enterSelect(self)

        def exitRule(self, listener:ParseTreeListener):
            if hasattr( listener, "exitSelect" ):
                listener.exitSelect(self)

        def accept(self, visitor:ParseTreeVisitor):
            if hasattr( visitor, "visitSelect" ):
                return visitor.visitSelect(self)
            else:
                return visitor.visitChildren(self)




    def select(self):

        localctx = QueryParser.SelectContext(self, self._ctx, self.state)
        self.enterRule(localctx, 2, self.RULE_select)
        self._la = 0 # Token type
        try:
            self.enterOuterAlt(localctx, 1)
            self.state = 13
            self.match(QueryParser.SELECT)
            self.state = 31
            self._errHandler.sync(self)
            token = self._input.LA(1)
            if token in [1]:
                self.state = 14
                self.match(QueryParser.T__0)
                pass
            elif token in [13]:
                self.state = 15
                self.match(QueryParser.ID)
                self.state = 18
                self._errHandler.sync(self)
                _la = self._input.LA(1)
                if _la==7:
                    self.state = 16
                    self.match(QueryParser.AS)
                    self.state = 17
                    self.match(QueryParser.ID)


                self.state = 28
                self._errHandler.sync(self)
                _la = self._input.LA(1)
                while _la==2:
                    self.state = 20
                    self.match(QueryParser.T__1)
                    self.state = 21
                    self.match(QueryParser.ID)
                    self.state = 24
                    self._errHandler.sync(self)
                    _la = self._input.LA(1)
                    if _la==7:
                        self.state = 22
                        self.match(QueryParser.AS)
                        self.state = 23
                        self.match(QueryParser.ID)


                    self.state = 30
                    self._errHandler.sync(self)
                    _la = self._input.LA(1)

                pass
            else:
                raise NoViableAltException(self)

            self.state = 33
            self.match(QueryParser.FROM)
            self.state = 34
            self.match(QueryParser.ID)
            self.state = 37
            self._errHandler.sync(self)
            _la = self._input.LA(1)
            if _la==7:
                self.state = 35
                self.match(QueryParser.AS)
                self.state = 36
                self.match(QueryParser.ID)


            self.state = 47
            self._errHandler.sync(self)
            _la = self._input.LA(1)
            while _la==2:
                self.state = 39
                self.match(QueryParser.T__1)
                self.state = 40
                self.match(QueryParser.ID)
                self.state = 43
                self._errHandler.sync(self)
                _la = self._input.LA(1)
                if _la==7:
                    self.state = 41
                    self.match(QueryParser.AS)
                    self.state = 42
                    self.match(QueryParser.ID)


                self.state = 49
                self._errHandler.sync(self)
                _la = self._input.LA(1)

            self.state = 51
            self._errHandler.sync(self)
            _la = self._input.LA(1)
            if _la==9:
                self.state = 50
                self.join_part()


            self.state = 54
            self._errHandler.sync(self)
            _la = self._input.LA(1)
            if _la==6:
                self.state = 53
                self.where_part()


        except RecognitionException as re:
            localctx.exception = re
            self._errHandler.reportError(self, re)
            self._errHandler.recover(self, re)
        finally:
            self.exitRule()
        return localctx


    class Join_partContext(ParserRuleContext):
        __slots__ = 'parser'

        def __init__(self, parser, parent:ParserRuleContext=None, invokingState:int=-1):
            super().__init__(parent, invokingState)
            self.parser = parser

        def INNER(self):
            return self.getToken(QueryParser.INNER, 0)

        def JOIN(self):
            return self.getToken(QueryParser.JOIN, 0)

        def ID(self, i:int=None):
            if i is None:
                return self.getTokens(QueryParser.ID)
            else:
                return self.getToken(QueryParser.ID, i)

        def ON(self):
            return self.getToken(QueryParser.ON, 0)

        def condicion(self):
            return self.getTypedRuleContext(QueryParser.CondicionContext,0)


        def AS(self):
            return self.getToken(QueryParser.AS, 0)

        def getRuleIndex(self):
            return QueryParser.RULE_join_part

        def enterRule(self, listener:ParseTreeListener):
            if hasattr( listener, "enterJoin_part" ):
                listener.enterJoin_part(self)

        def exitRule(self, listener:ParseTreeListener):
            if hasattr( listener, "exitJoin_part" ):
                listener.exitJoin_part(self)

        def accept(self, visitor:ParseTreeVisitor):
            if hasattr( visitor, "visitJoin_part" ):
                return visitor.visitJoin_part(self)
            else:
                return visitor.visitChildren(self)




    def join_part(self):

        localctx = QueryParser.Join_partContext(self, self._ctx, self.state)
        self.enterRule(localctx, 4, self.RULE_join_part)
        self._la = 0 # Token type
        try:
            self.enterOuterAlt(localctx, 1)
            self.state = 56
            self.match(QueryParser.INNER)
            self.state = 57
            self.match(QueryParser.JOIN)
            self.state = 58
            self.match(QueryParser.ID)
            self.state = 61
            self._errHandler.sync(self)
            _la = self._input.LA(1)
            if _la==7:
                self.state = 59
                self.match(QueryParser.AS)
                self.state = 60
                self.match(QueryParser.ID)


            self.state = 63
            self.match(QueryParser.ON)
            self.state = 64
            self.condicion()
        except RecognitionException as re:
            localctx.exception = re
            self._errHandler.reportError(self, re)
            self._errHandler.recover(self, re)
        finally:
            self.exitRule()
        return localctx


    class Where_partContext(ParserRuleContext):
        __slots__ = 'parser'

        def __init__(self, parser, parent:ParserRuleContext=None, invokingState:int=-1):
            super().__init__(parent, invokingState)
            self.parser = parser

        def WHERE(self):
            return self.getToken(QueryParser.WHERE, 0)

        def condicion(self, i:int=None):
            if i is None:
                return self.getTypedRuleContexts(QueryParser.CondicionContext)
            else:
                return self.getTypedRuleContext(QueryParser.CondicionContext,i)


        def LOGICO(self, i:int=None):
            if i is None:
                return self.getTokens(QueryParser.LOGICO)
            else:
                return self.getToken(QueryParser.LOGICO, i)

        def getRuleIndex(self):
            return QueryParser.RULE_where_part

        def enterRule(self, listener:ParseTreeListener):
            if hasattr( listener, "enterWhere_part" ):
                listener.enterWhere_part(self)

        def exitRule(self, listener:ParseTreeListener):
            if hasattr( listener, "exitWhere_part" ):
                listener.exitWhere_part(self)

        def accept(self, visitor:ParseTreeVisitor):
            if hasattr( visitor, "visitWhere_part" ):
                return visitor.visitWhere_part(self)
            else:
                return visitor.visitChildren(self)




    def where_part(self):

        localctx = QueryParser.Where_partContext(self, self._ctx, self.state)
        self.enterRule(localctx, 6, self.RULE_where_part)
        self._la = 0 # Token type
        try:
            self.enterOuterAlt(localctx, 1)
            self.state = 66
            self.match(QueryParser.WHERE)
            self.state = 67
            self.condicion()
            self.state = 72
            self._errHandler.sync(self)
            _la = self._input.LA(1)
            while _la==11:
                self.state = 68
                self.match(QueryParser.LOGICO)
                self.state = 69
                self.condicion()
                self.state = 74
                self._errHandler.sync(self)
                _la = self._input.LA(1)

        except RecognitionException as re:
            localctx.exception = re
            self._errHandler.reportError(self, re)
            self._errHandler.recover(self, re)
        finally:
            self.exitRule()
        return localctx


    class CondicionContext(ParserRuleContext):
        __slots__ = 'parser'

        def __init__(self, parser, parent:ParserRuleContext=None, invokingState:int=-1):
            super().__init__(parent, invokingState)
            self.parser = parser

        def OPERADOR(self):
            return self.getToken(QueryParser.OPERADOR, 0)

        def ID(self, i:int=None):
            if i is None:
                return self.getTokens(QueryParser.ID)
            else:
                return self.getToken(QueryParser.ID, i)

        def INT(self):
            return self.getToken(QueryParser.INT, 0)

        def getRuleIndex(self):
            return QueryParser.RULE_condicion

        def enterRule(self, listener:ParseTreeListener):
            if hasattr( listener, "enterCondicion" ):
                listener.enterCondicion(self)

        def exitRule(self, listener:ParseTreeListener):
            if hasattr( listener, "exitCondicion" ):
                listener.exitCondicion(self)

        def accept(self, visitor:ParseTreeVisitor):
            if hasattr( visitor, "visitCondicion" ):
                return visitor.visitCondicion(self)
            else:
                return visitor.visitChildren(self)




    def condicion(self):

        localctx = QueryParser.CondicionContext(self, self._ctx, self.state)
        self.enterRule(localctx, 8, self.RULE_condicion)
        try:
            self.enterOuterAlt(localctx, 1)
            self.state = 79
            self._errHandler.sync(self)
            la_ = self._interp.adaptivePredict(self._input,11,self._ctx)
            if la_ == 1:
                self.state = 75
                self.match(QueryParser.ID)
                pass

            elif la_ == 2:
                self.state = 76
                self.match(QueryParser.ID)
                self.state = 77
                self.match(QueryParser.T__2)
                self.state = 78
                self.match(QueryParser.ID)
                pass


            self.state = 81
            self.match(QueryParser.OPERADOR)
            self.state = 87
            self._errHandler.sync(self)
            la_ = self._interp.adaptivePredict(self._input,12,self._ctx)
            if la_ == 1:
                self.state = 82
                self.match(QueryParser.ID)
                pass

            elif la_ == 2:
                self.state = 83
                self.match(QueryParser.ID)
                self.state = 84
                self.match(QueryParser.T__2)
                self.state = 85
                self.match(QueryParser.ID)
                pass

            elif la_ == 3:
                self.state = 86
                self.match(QueryParser.INT)
                pass


        except RecognitionException as re:
            localctx.exception = re
            self._errHandler.reportError(self, re)
            self._errHandler.recover(self, re)
        finally:
            self.exitRule()
        return localctx





