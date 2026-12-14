from contextlib import contextmanager
from typing import Any

import pymysql


def connect(**overrides: Any):
    params: dict[str, Any] = {
        "host": "127.0.0.1",
        "port": 3306,
        "user": "root",
        "password": "080406",
        "database": "scott",
        "charset": "utf8mb4",
        "cursorclass": pymysql.cursors.DictCursor,  # 让结果变成 dict，而不是 tuple
        "autocommit": False,
    }
    params.update(overrides)
    return pymysql.connect(**params)


@contextmanager
def get_cursor():
    conn = connect()
    cur = conn.cursor()
    try:
        yield cur
        conn.commit()
    except Exception:
        conn.rollback()
        raise
    finally:
        cur.close()
        conn.close()


# 1、使用两种方式查询所有员工信息
with get_cursor() as cur:
    cur.execute("SELECT * FROM emp")
    rows = cur.fetchall()
    print(rows)
with get_cursor() as cur:
    cur.execute("SELECT empno, ename, job, mgr, hiredate, sal, comm, deptno FROM emp")
    rows = cur.fetchall()
    print(rows)

# 2、查询员工编号，员工姓名，员工职位，员工月薪，部门编号
with get_cursor() as cur:
    cur.execute("SELECT empno, ename,job, sal,deptno FROM emp")
    rows = cur.fetchall()
    print(rows)
# 3、月薪上调20%  查询所有员工上调后的月薪
with get_cursor() as cur:
    cur.execute("SELECT ename,sal*1.2 as sal FROM emp")
    rows = cur.fetchall()
    print(rows)
# 4、员工试用期6个月，6个月之后月薪上调20%，查询所有员工第一年的年薪
with get_cursor() as cur:
    cur.execute(
        "SELECT ename,IF(CURDATE() > DATE_ADD(hiredate, INTERVAL 6 MONTH),sal*1.2*6+sal*6,sal/1.2*6+sal*6) as sal FROM emp"
    )
    rows = cur.fetchall()
    print(rows)
# 5、查询所有员工第一年（包含上题上调后的）的工资总和（包含奖金），员工姓名，员工编号
with get_cursor() as cur:
    cur.execute(
        "SELECT empno,ename,IF(CURDATE() > DATE_ADD(hiredate, INTERVAL 6 MONTH),sal*1.2*6+sal*6,sal/1.2*6+sal*6) as sal FROM emp"
    )
    rows = cur.fetchall()
    print(rows)
# 6、查询员工表中共有哪几种岗位
with get_cursor() as cur:
    cur.execute("SELECT job FROM emp GROUP BY job;")
    rows = cur.fetchall()
    print(rows)
# 查询职位为salesman的员工编号，职位，入职日期
with get_cursor() as cur:
    cur.execute("SELECT empno,ename,hiredate FROM emp WHERE job = 'salesman';")
    rows = cur.fetchall()
    print(rows)
# 7、查询部门编号不在10部门的员工姓名、部门编号。
with get_cursor() as cur:
    cur.execute("SELECT ename,deptno FROM emp WHERE deptno != 10;")
    rows = cur.fetchall()
    print(rows)
# 8、查询入职日期在82年至85年的员工姓名，入职日期。
with get_cursor() as cur:
    cur.execute(
        "SELECT ename,hiredate FROM emp WHERE hiredate >= '1982-01-01' AND hiredate < '1986-01-01';"
    )
    rows = cur.fetchall()
    print(rows)
# 9、.查询月薪在3000到5000的员工姓名，月薪。
with get_cursor() as cur:
    cur.execute("SELECT ename,sal FROM emp WHERE sal >=3000  AND sal <= 5000;")
    rows = cur.fetchall()
    print(rows)
# 10、查询部门编号为10或者20的员工姓名，部门编号
with get_cursor() as cur:
    cur.execute("SELECT ename,deptno FROM emp WHERE deptno =10  OR deptno = 20;")
    rows = cur.fetchall()
    print(rows)
# 11、查询经理编号为7902, 7566, 7788的员工姓名，经理编号。
with get_cursor() as cur:
    cur.execute("SELECT ename,mgr FROM emp WHERE mgr IN (7902, 7566, 7788) ;")
    rows = cur.fetchall()
    print(rows)
# 12、查询员工姓名以W开头的员工姓名。
with get_cursor() as cur:
    cur.execute("SELECT ename FROM emp WHERE LEFT(ename,1)='W' ;")
    rows = cur.fetchall()
    print(rows)
# 13、查询员工姓名倒数第2个字符为T的员工姓名。
with get_cursor() as cur:
    cur.execute("SELECT ename FROM emp WHERE SUBSTR(ename, -2, 1)='T' ;")
    rows = cur.fetchall()
    print(rows)
# 14、查询奖金为空的员工姓名，奖金。
with get_cursor() as cur:
    cur.execute("SELECT ename,comm FROM emp WHERE comm IS NULL ;")
    rows = cur.fetchall()
    print(rows)
# 15、查询工资超过2000并且职位是MANAGER,或者职位是SALESMAN的员工姓名、职位、工资
with get_cursor() as cur:
    cur.execute(
        "SELECT ename,job,sal FROM emp WHERE (sal>2000 AND job = 'MANAGER') or job = 'SALESMAN' ;"
    )
    rows = cur.fetchall()
    print(rows)
# 16、查询工资超过2000并且职位是 MANAGER或SALESMAN的员工姓名、职位、工资。
with get_cursor() as cur:
    cur.execute(
        "SELECT ename,job,sal FROM emp WHERE sal>2000 AND (job = 'MANAGER' or job = 'SALESMAN') ;"
    )
    rows = cur.fetchall()
    print(rows)
# 17、查询部门在10或者20，并且工资在3000到5000之间的员工姓名、部门、工资。
with get_cursor() as cur:
    cur.execute(
        "SELECT ename,deptno,sal FROM emp WHERE sal>=3000 AND sal<=5000 AND (deptno = 10 or deptno = 20) ;"
    )
    rows = cur.fetchall()
    print(rows)
# 18、查询入职日期在81年，并且职位不是SALES开头的员工姓名、入职日期、职位
with get_cursor() as cur:
    cur.execute(
        "SELECT ename,hiredate,job FROM emp WHERE YEAR(hiredate) = '1981' AND job NOT LIKE 'SALES%' ;"
    )
    rows = cur.fetchall()
    print(rows)
# 19、查询职位为SALESMAN或MANAGER，部门编号为10或者20，姓名包含A的员工姓名、职位、部门编号。
with get_cursor() as cur:
    cur.execute(
        "SELECT ename,deptno,job FROM emp WHERE (job = 'SALESMAN' OR job = 'MANAGER') AND (deptno=10 OR deptno=20) AND ename LIKE '%A%';"
    )
    rows = cur.fetchall()
    print(rows)
# 20、查询部门在20或30的员工姓名，部门编号，并按照工资升序排序
with get_cursor() as cur:
    cur.execute(
        "SELECT ename,deptno,sal FROM emp WHERE deptno=20 OR deptno=30 ORDER BY sal;"
    )
    rows = cur.fetchall()
    print(rows)
# 21、查询工资在2000-3000之间，部门不在10号的员工姓名，部门编号，工资，并按照部门升序，工资降序排序。
# 22、查询入职日期在82年至83年之间，职位以SALES或者MAN开头的员工姓名，入职日期，职位，并按照入职日期降序排序
# 23、查询入职日期最早的前5名员工姓名，入职日期。
# 24、查询工作在CHICAGO并且入职日期最早的前2名员工姓名，入职日期。
# 25、按照每页显示5条记录，分别查询第1页，第2页，第3页信息，要求显示员工姓名、入职日期。
# 26、查询入职时间在1982-7-9之后，并且不从事SALESMAN工作的员工姓名、入职时间、职位
# 27、查询员工姓名的第三个字母是a的员工姓名。
# 28、查询除了10、20号部门以外的员工姓名、部门编号。
# 29、查询部门号为30号员工的信息，先按工资降序排序，再按姓名升序排序。
