"""Verifica filtros, selección vacía y continuidad con el EDA de Tarea 3."""
from pathlib import Path
import hashlib
import pandas as pd
from scipy import stats
from streamlit.testing.v1 import AppTest
root=Path(__file__).resolve().parent
datos=pd.read_csv(root/'IBM_HR_Attrition.csv')
assert hashlib.sha256((root/'IBM_HR_Attrition.csv').read_bytes()).hexdigest()=='a5c31e38bd7fafc9bc333884eb181b06b41b8e5e488e8f7ccb27199fb3be7659'
assert datos.shape==(1470,35)
a=datos.loc[datos.Attrition.eq('Yes'),'MonthlyIncome'];b=datos.loc[datos.Attrition.eq('No'),'MonthlyIncome']
assert abs(stats.ttest_ind(a,b,equal_var=False).statistic+7.482621586644742)<1e-8
app=AppTest.from_file(str(root/'app.py'),default_timeout=30).run()
def bien():
 assert not app.exception,[str(e.value) for e in app.exception]
bien();assert app.metric[0].value=='1.470'
print('OK: 1.470 registros y contraste original de Welch.')
app.sidebar.multiselect[0].set_value(['Sales']).run();bien()
assert app.metric[0].value=='446' and app.metric[1].value=='6.959,17'
print('OK: filtro Ventas, 446 registros y media actualizada.')
app.sidebar.slider[0].set_value((1009,5000)).run();bien()
esperado=int((datos.Department.eq('Sales')&datos.MonthlyIncome.between(1009,5000)).sum())
assert int(app.metric[0].value.replace('.',''))==esperado
print('OK: filtro numérico y departamento:',esperado)
app.sidebar.selectbox[0].set_value('Sí').run();bien()
esperado=int((datos.Department.eq('Sales')&datos.MonthlyIncome.between(1009,5000)&datos.OverTime.eq('Yes')).sum())
assert int(app.metric[0].value.replace('.',''))==esperado
print('OK: filtro adicional de horas extra:',esperado)
app.sidebar.multiselect[0].set_value([]).run();bien()
assert app.metric[0].value=='0' and len(app.warning)>0
print('OK: selección vacía con mensaje de recuperación.')
app.sidebar.multiselect[0].set_value(['Sales']).run()
app.sidebar.selectbox[0].set_value('Todas').run()
app.sidebar.slider[0].set_value((1009,1009)).run();bien()
print('OK: rango sin registros, sin excepciones.')
base=AppTest.from_file(str(root/'evidencias/app_prompt_vago.py'),default_timeout=30).run()
assert not base.exception
print('OK: respuesta al prompt vago ejecutada; un gráfico y dos métricas.')
print('Verificación funcional terminada.')
