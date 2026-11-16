
from unittest.mock import patch
from data_link_layer.files.interfaces import read_interfaces


# NET-DL-001: verifica che la funzione restituisca una lista vuota
# quando /sys/class/net non esiste
@patch("data_link_layer.files.interfaces.os.path.exists")
def test_ifaces_missing(mock_exists):
  mock_exists.return_value = False
  # Simula che il percorso /sys/class/net non esista
  res = read_interfaces()
  # Esegue la funzione originale di KERNI
  assert isinstance(res, list)
  # Verifica che il risultato sia una lista
  assert res == []
  # Verifica che la lista sia vuota


"""
def read_interfaces():
  net_path = '/sys/class/net'
  if not os.path.exists(net_path):
    return []
    # se nel sistema operativo della macchina che pinga kerni non trovo niente, mi viene 
    # restituita una lista vuota
  interfaces = []
  #poi dichiaro la lista di interfacce 
  for iface in os.listdir(net_path):
    iface_path = os.path.join(net_path, iface)
    # per ogni interfaccia (iface) trovata in /sys/class/net creo un path composto da 
    # /sys/class/net + il nome dell'interfaccia (ad es. /sys/class/net/ens33) 
    eth_addr = '00:00:00:00:00:00'
    # inizializzo il mac address dell'interfaccia
    mac_file = os.path.join(iface_path, 'address')
    # qui non capisco ma in /sys/class/net troverò il mac
    if os.path.exists(mac_file):
      try:
        with open(mac_file, 'r') as f:
          eth_addr = f.read().strip()
      except Exception:
        pass
    # se il percorso esiste leggo il valore e tolgo gli spazi vuoti
    state = 'unknown'
    # inizializzo lo stato dell'interfaccia (che poi sarà up o down)
    state_file = os.path.join(iface_path, 'operstate')
    # controllo se lo stato esiste ...
    if os.path.exists(state_file):
      try:
        with open(state_file, 'r') as f:
          state = f.read().strip()
      # e se esiste lo prendo e tolgo gli spazi vuoti
      except Exception:
        pass

   
    interfaces.append({
      'iface': iface,
      'eth_addr': eth_addr,
      'state': state
    })
    
  # Restituisce la struttura dati completa con tutte le interfacce rilevate
  return interfaces

  # poi aggiungo le interfacce trovate alla lista interfaces mettendo nome interfaccia,
  # indirizzo e stato

  """