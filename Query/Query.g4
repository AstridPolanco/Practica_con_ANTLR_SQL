grammar Query;

// Regla inicial
start: select EOF;

//REGLAS SINTÁCTICAS
select: SELECT ( '*' | ID (AS ID)? (',' ID (AS ID)?)* ) 
        FROM ID (AS ID)? (',' ID (AS ID)?)* join_part? 
        where_part?;

join_part: INNER JOIN ID (AS ID)? ON condicion;

where_part: WHERE condicion (LOGICO condicion)*;

condicion: (ID | ID '.' ID) OPERADOR (ID | ID '.' ID | INT);

//REGLAS LÉXICAS
SELECT  : 'SELECT' | 'select';
FROM    : 'FROM'   | 'from';
WHERE   : 'WHERE'  | 'where';
AS      : 'AS'     | 'as';
JOIN    : 'JOIN'   | 'join';
INNER   : 'INNER'  | 'inner';
ON      : 'ON'     | 'on';
LOGICO  : 'AND' | 'and' | 'OR' | 'or';

OPERADOR: '<'|'>'|'<='|'>='|'=='|'!='|'=';
ID      : [a-zA-Z][a-zA-Z0-9_]*;
INT     : [0-9]+;
WS      : [ \t\r\n]+ -> skip;