cd ./src
cp ./firewall.py ../pox/ext/
cp ./rules.py ../pox/ext/
cp ./rules.json ../pox/ext/
cp ./custom_pox_l2.py ../pox/pox/forwarding
cd ../pox
sudo sudo ./pox.py forwarding.custom_pox_l2 firewall
rm -f ./pox/forwarding/custom_pox_l2.*
rm -f ./ext/firewall.*
rm -f ./ext/rules.*