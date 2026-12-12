import pytest
from tabulate import tabulate, SEPARATING_LINE

@pytest.mark.parametrize('fmt', ['plain','simple','pipe','github','orgtbl'])
@pytest.mark.parametrize('align', ['top','center','bottom'])
def test_alignment(fmt, align):
    result = tabulate([['first\nsecond\nthird','MARK']],tablefmt=fmt,rowalign=align)
    lines = result.splitlines()
    expected = {'top':'first','center':'second','bottom':'third'}[align]
    assert expected in next(line for line in lines if 'MARK' in line), result

@pytest.mark.parametrize('fmt', ['plain','simple','pipe','github','orgtbl'])
def test_separator_does_not_consume_alignment(fmt):
    result = tabulate([['first\nsecond','ONE'],SEPARATING_LINE,['third\nfourth','TWO']],tablefmt=fmt,rowalign=['bottom','top'])
    lines = result.splitlines()
    assert 'second' in next(line for line in lines if 'ONE' in line), result
    assert 'third' in next(line for line in lines if 'TWO' in line), result

@pytest.mark.parametrize('fmt', ['plain','simple','pipe'])
def test_default_and_single_line(fmt):
    rows = [['first\nsecond','ONE'],['third','TWO']]
    assert tabulate(rows,tablefmt=fmt) == tabulate(rows,tablefmt=fmt,rowalign='top')
    assert tabulate([['first','ONE']],tablefmt=fmt,rowalign='bottom') == tabulate([['first','ONE']],tablefmt=fmt)

@pytest.mark.parametrize('fmt',['plain','simple','pipe'])
def test_header_and_separators(fmt):
    result=tabulate([SEPARATING_LINE,['first\nsecond','ONE'],SEPARATING_LINE],headers=['A','B'],tablefmt=fmt,rowalign='bottom')
    assert 'second' in next(line for line in result.splitlines() if 'ONE' in line), result
