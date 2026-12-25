"""Agrega las piezas de la mina al Taller (usa agrega.py)."""
import subprocess,sys,os
A=os.path.dirname(os.path.abspath(__file__));OUT=sys.argv[1] if len(sys.argv)>1 else os.path.join(A,'3d','out')
G,C=170,270 # pixeles por casilla con que se dibujo cada hoja
L='''mina_riel_recto_corto|Riel recto corto|G|libre|.4
mina_riel_curva_45|Riel curva corta|G|libre|.4
mina_riel_curva_abierta|Riel curva abierta|G|libre|.4
mina_riel_desvio|Riel con desvío|G|libre|.4
mina_riel_desvio_doble|Riel con desvío doble|G|libre|.4
mina_riel_cruce|Cruce de rieles|G|libre|.4
mina_riel_tope|Tope de riel|G|dificil|.4
mina_riel_enterrado|Riel enterrado|G|libre|.3
mina_riel_enterrado_curva|Riel enterrado curva|G|libre|.3
mina_riel_roto|Riel roto|G|dificil|.4
mina_tornamesa|Tornamesa de rieles|G|libre|.35
mina_puente_riel|Puente con riel|G|puente|.5
mina_puente_riel_curva|Puente con riel curva|G|puente|.5|--arco
mina_puente_vigas|Puente de vigas|G|puente|.5
mina_puente_tablones|Puente de tablones|G|puente|.5
mina_puente_suelto|Tablones de paso|G|puente|.5
mina_puente_curvo|Puente curvo|G|puente|.5|--arco
mina_puente_roto|Puente roto|G|libre|.5
mina_pasarela|Pasarela|G|puente|.5
mina_pasarela_corta|Pasarela corta|G|puente|.5
mina_pasarela_esquina|Pasarela esquina|G|puente|.52
mina_pasarela_giro_45|Pasarela giro|G|puente|.52|--arco
mina_escalera_ancha|Escalera de tablas|G|puente|.54
mina_escalera_corta|Escalones|G|puente|.54
mina_plataforma_grande|Plataforma grande|G|puente|.5
mina_plataforma_mediana|Plataforma mediana|G|puente|.5
mina_plataforma_chica|Plataforma chica|G|puente|.5
mina_plataforma_vieja|Plataforma vieja|G|puente|.5
mina_anden|Andén de madera|G|puente|.45
mina_andamio|Andamio|G|dificil|1
mina_baranda|Baranda|G|tope|1
mina_baranda_curva|Baranda curva|G|tope|1|--arco
mina_baranda_rota|Baranda rota|G|dificil|1
mina_grua_giratoria|Grúa giratoria|C|tope|1
mina_grua_chica|Grúa chica|C|tope|1|--mueve
mina_malacate|Malacate|C|dificil|1|--mueve
mina_pozo_con_reja|Pozo con reja|C|libre|.2
mina_vagoneta_vacia|Vagoneta vacía|C|tope|1|--mueve
mina_vagoneta_piedra|Vagoneta con piedra|C|tope|1|--mueve
mina_vagoneta_cristales|Vagoneta con cristales|C|tope|1|--mueve|--luz|1.8|--color|255,70,70
mina_vagoneta_volcada|Vagoneta volcada|C|tope|1|--mueve
mina_barril_polvora|Barril de pólvora|C|dificil|1|--mueve
mina_barriles_polvora|Barriles de pólvora|C|dificil|1|--mueve
mina_pila_de_tablones|Pila de tablones|C|dificil|1|--mueve
mina_pila_de_troncos|Pila de troncos|C|tope|1|--mueve
mina_tablones_tirados|Tablones tirados|C|dificil|1|--mueve
mina_bloques_de_piedra|Bloques de piedra|C|tope|1|--mueve
mina_bloques_sueltos|Bloques sueltos|C|dificil|1|--mueve
mina_caja_abierta|Caja abierta|C|dificil|1|--mueve
mina_caja_con_mineral|Caja con mineral|C|dificil|1|--mueve
mina_caja_rota|Caja rota|C|dificil|1|--mueve
mina_carreton|Carretón de mano|C|tope|1|--mueve
mina_herramientas_tiradas|Picos y pala|C|libre|1|--mueve
mina_banco_de_trabajo|Banco de trabajo minero|C|dificil|1|--mueve
mina_mesa_larga|Mesa larga de minero|C|dificil|1|--mueve
mina_lona|Lona|C|libre|1|--mueve
mina_brasero_de_hierro|Fogata de hierro|C|dificil|1|--mueve|--luz|3.6|--color|255,168,84
mina_lampara_azul|Lámpara azul|C|libre|1|--mueve|--luz|2.4|--color|90,220,235
mina_cristal_rojo_gigante|Cristal rojo gigante|G|tope|1|--luz|4|--color|255,60,70
mina_cristal_rojo_mediano|Cristal rojo mediano|G|tope|1|--luz|2.6|--color|255,60,70
mina_cristal_rojo_chico|Cristal rojo chico|G|dificil|1|--luz|1.8|--color|255,60,70
mina_cristal_rojo_agujas|Agujas de cristal rojo|G|dificil|1|--luz|2|--color|255,60,70
mina_borde_cristal_rojo|Borde de cristal rojo|G|dificil|1|--luz|2|--color|255,60,70
mina_borde_cristal_rojo_curva|Borde de cristal rojo curvo|G|dificil|1|--luz|2|--color|255,60,70
mina_cristal_blanco_chico|Cristal claro chico|G|dificil|1|--luz|1.4|--color|190,220,255
mina_raices|Raíces|G|dificil|.8
mina_raices_luminosas|Raíces luminosas|G|dificil|.8|--luz|2.4|--color|255,200,90
mina_hongos_bola|Hongos bola|G|dificil|1
mina_hongos_dorados|Hongos dorados|G|libre|1
mina_desnivel|Desnivel de roca|G|tope|.1
mina_desnivel_curva_afuera|Desnivel curva hacia afuera|G|tope|.1
mina_desnivel_curva_adentro|Desnivel curva hacia adentro|G|tope|.1
mina_meseta|Meseta de roca|G|dificil|.1
mina_derrumbe|Derrumbe|G|tope|1
mina_penasco|Peñasco|G|tope|1
mina_abismo_grande|Abismo grande|G|abismo|0
mina_abismo_mediano|Abismo mediano|G|abismo|0
mina_abismo_chico|Abismo chico|G|abismo|0
mina_abismo_largo|Grieta larga|G|abismo|0'''
for l in L.split('\n'):
    i,n,p,paso,z,*x=l.split('|');r=subprocess.run([sys.executable,os.path.join(A,'agrega.py'),f'{OUT}/{i}.png',i,'--nombre',n,'--cat','mina','--catnombre','Mina','--ppu',str(G if p=='G' else C),'--paso',paso,'--altura',z,'--sin-margen',*x],capture_output=True,text=True);print((r.stdout+r.stderr).strip()[-200:])
