Vagrant.configure("2") do |config|
  config.vm.box = "ubuntu/bionic64"

  # Máquina virtual do Zabbix Server
  config.vm.define "zabbix" do |zabbix|
    zabbix.vm.network "private_network", ip: "192.168.99.10"
    zabbix.vm.provider "virtualbox" do |vb|
      vb.memory = "4096"
      vb.name = "zabbix-server"
    end
  end

  # Máquina virtual do Prometheus
  config.vm.define "prometheus" do |prom|
    prom.vm.network "private_network", ip: "192.168.99.11"
    prom.vm.provider "virtualbox" do |vb|
      vb.memory = "2048"
      vb.name = "prometheus-server"
    end
  end

  # Máquina virtual isolada para o CineLabs (Aplicação e Métricas)
  config.vm.define "cinelabs" do |flix|
    flix.vm.box = "centos/7"
    flix.vm.box_check_update = false
    flix.vm.network "private_network", ip: "192.168.99.13", dns: "8.8.8.8"
    flix.vm.provider "virtualbox" do |vb|
      vb.memory = "1024"
      vb.name = "cinelabs-app"
    end

    flix.vm.provision "shell", inline: <<-SHELL
      echo "A preparar o ambiente do CineLabs..."
      sudo yum install -y epel-release python python-pip git wget vim
      sudo yum install -y yum-utils device-mapper-persistent-data lvm2
      sudo yum-config-manager --add-repo https://download.docker.com/linux/centos/docker-ce.repo
      sudo yum install -y docker-ce
      sudo systemctl enable docker
      sudo systemctl start docker
      sudo curl -L "https://github.com/docker/compose/releases/download/1.29.2/docker-compose-$(uname -s)-$(uname -m)" -o /usr/local/bin/docker-compose
      sudo chmod +x /usr/local/bin/docker-compose
      echo "CineLabs pronto a utilizar!"
    SHELL
  end

  # Máquina virtual do Graylog (Centralização de Logs com 6GB de RAM)
  config.vm.define "graylog" do |log|
    log.vm.box = "centos/7"
    log.vm.box_check_update = false
    log.vm.network "private_network", ip: "192.168.99.14", dns: "8.8.8.8"
    log.vm.provider "virtualbox" do |vb|
      vb.memory = "6144"
      vb.name = "graylog-server"
    end

    log.vm.provision "shell", inline: <<-SHELL
      echo "A preparar o ambiente do Graylog..."
      sudo yum install -y epel-release java-1.8.0-openjdk-headless pwgen curl wget vim
      
      # Instalar MongoDB (necessário para o Graylog)
      sudo bash -c 'cat << EOL > /etc/yum.repos.d/mongodb-org-4.2.repo
[mongodb-org-4.2]
name=MongoDB Repository
baseurl=https://repo.mongodb.org/yum/redhat/7/mongodb-org/4.2/x86_64/
gpgcheck=1
enabled=1
gpgkey=https://www.mongodb.org/static/pgp/server-4.2.asc
EOL'
      sudo yum install -y mongodb-org
      sudo systemctl daemon-reload
      sudo systemctl enable mongod
      sudo systemctl start mongod

      # Instalar Elasticsearch
      rpm --import https://artifacts.elastic.co/GPG-KEY-elasticsearch
      sudo bash -c 'cat << EOL > /etc/yum.repos.d/elasticsearch.repo
[elasticsearch-6.x]
name=Elasticsearch repository for 6.x packages
baseurl=https://artifacts.elastic.co/packages/6.x/yum
gpgcheck=1
gpgkey=https://artifacts.elastic.co/GPG-KEY-elasticsearch
enabled=1
autorefresh=true
type=rpm-md
EOL'
      sudo yum install -y elasticsearch
      sudo sed -i 's/#cluster.name:.*/cluster.name: graylog/' /etc/elasticsearch/elasticsearch.yml
      sudo systemctl daemon-reload
      sudo systemctl enable elasticsearch
      sudo systemctl start elasticsearch

      # Instalar Graylog
      rpm -Uvh https://packages.graylog.org/repo/packages-graylog-repository_latest.rpm
      sudo yum install -y graylog-server
      sudo systemctl daemon-reload
      sudo systemctl enable graylog-server
      
      echo "Graylog instalado com sucesso na VM!"
    SHELL
  end
end
