# Laboratório de Monitoramento e Observabilidade Multi-VM

Ambiente prático de monitoramento contínuo e observabilidade construído sobre máquinas virtuais gerenciadas com **Vagrant** e **VirtualBox**, integrando **Prometheus**, **Grafana**, **Zabbix**, **Graylog**, **Docker** e **Apache JMeter** para coleta de métricas, análise de disponibilidade, visualização em dashboards, troubleshooting e testes de carga.

---

## Arquitetura do Ambiente

O laboratório simula uma infraestrutura distribuída composta por múltiplos nós Linux (Ubuntu e CentOS 7) comunicando em rede privada:

| Host / VM | IP | Sistema | Serviços & Exporters |
| :--- | :--- | :--- | :--- |
| **prometheus** (`ubuntu-bionic`) | `192.168.99.11` | Ubuntu | Prometheus (`9090`), Node Exporter (`9100`), Zabbix Agent (`10050`) |
| **cinelabs** (`cinelabs.dexter.com.br`) | `192.168.99.13` | CentOS 7 | Apache HTTP (`80`), Jenkins (`8080`), Jenkins Exporter (`9118`), MongoDB Exporter (`9001`), Container Metrics Exporter (`8081`), Node Exporter (`9100`), Zabbix Agent (`10050`) |
| **graylog** (`graylog.dexter.com.br`) | `192.168.99.14` | Ubuntu | Grafana (`3000`), Graylog, Node Exporter (`9100`), Zabbix Agent (`10050`) |
| **zabbix** | — | Linux | Zabbix Server (`10051`), Interface Web, Monitoramento SNMP / ICMP / Agent |

---

## O que foi implementado e validado

* **Provisionamento Multi-VM:** orquestração de máquinas virtuais com Vagrant e VirtualBox em rede privada.
* **Coleta de Métricas com Prometheus:** configuração de *scrape targets* para hosts Linux (`node_exporter`), serviços de CI/CD (`jenkins`), bancos de dados (`mongodb_exporter`), Grafana e containers (`8081`).
* **Visualização no Grafana:** configuração de *datasources*, importação e correção de dashboards (`Node Exporter Full` e `Docker and Host Monitoring w/ Prometheus`) e ajuste de consultas PromQL.
* **Monitoramento de Infraestrutura e Topologia no Zabbix:** cadastro de hosts, templates Linux/ICMP/SNMP, acompanhamento de incidentes (`Problems` / `RESOLVED`) e mapa de rede (`Dexter`).
* **Testes de Carga com Apache JMeter:** execução de requisições HTTP contra o servidor Apache (`192.168.99.13`) para observar latência, disponibilidade e comportamento das métricas sob carga.

---

## Desafios Técnicos e Troubleshooting Real

Durante a construção e manutenção do laboratório, foram diagnosticados e resolvidos problemas reais de infraestrutura:

1. **Permissão de socket do Docker no CentOS 7:** ajuste de execução privilegiada para gerenciamento de containers na VM `cinelabs`.
2. **Incompatibilidade do `cAdvisor` com Kernel `3.10` (CentOS 7):** o container oficial falhava na inicialização por ausência de diretórios compostos de *cgroup* (`cpuacct,cpu`) e travamento de `inotify`. Como solução, foi desenvolvido um *exporter* leve em Python expondo `/metrics` na porta `8081` com contagem real de containers ativos.
3. **Persistência pós-reboot com `systemd`:** criação de *unit* dedicada (`cadvisor-8081.service`) com `Restart=always` e `systemctl enable` para garantir subida automática após reinicializações das VMs.
4. **Correção de Painéis no Grafana:** alinhamento do nome do *datasource* (`prometheus`) e ajuste de queries que exibiam `No data` ou `N/A`.
5. **Acesso local sem interferência de Proxy:** diagnóstico de bloqueio de proxy no navegador ao acessar `192.168.99.11:9090` e liberação da sub-rede local.

---

## Evidências do Laboratório

* `docs/img/01-vagrant-status-vms-ativas.png` — Estado das VMs em execução via Vagrant.
* `docs/img/02-prometheus-targets-todos-up.png` — Todos os endpoints ativos (`UP`) no Prometheus.
* `docs/img/03-grafana-node-exporter-graylog.png` — Dashboard *Node Exporter Full* (`graylog.dexter.com.br`).
* `docs/img/04-grafana-node-exporter-cinelabs.png` — Dashboard *Node Exporter Full* (`cinelabs`).
* `docs/img/05-grafana-docker-and-host-monitoring.png` — Monitoramento de host e containers no Grafana.
* `docs/img/06-zabbix-hosts-configurados.png` — Hosts e templates ativos no Zabbix.
* `docs/img/07-zabbix-dashboard-problemas-resolvidos.png` — Dashboard do Zabbix com histórico de incidentes resolvidos.
* `docs/img/08-zabbix-mapa-rede-dexter.png` — Mapa de topologia e latência de rede no Zabbix.

---

## Tecnologias Utilizadas

`Linux (Ubuntu & CentOS 7)` • `Vagrant` • `VirtualBox` • `Prometheus` • `Grafana` • `Zabbix` • `Graylog` • `Docker` • `Python` • `Go` • `Systemd` • `Apache HTTP` • `Apache JMeter`
