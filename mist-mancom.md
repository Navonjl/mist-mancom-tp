# Linux Luminarium 
## Split-piping stderr and stdout

```sh
/challenge/hack 2> >(/challenge/the) 1> >(/challenge/planet)
```
> pwn.college{wsOZHpffnFuPXRFs3AUYKx_Zcrc.dFDNwYDL3UTN0czW}

## Multiple Globs

```sh
cd /challenge/files
../run *p*
```

> pwn.college{kgXPEzgBf0YBnOMaKx0z_mt-br_.QXycTO2EDL3UTN0czW}

## Snooping on configurations

```sh
flag_getter --key $(cat /home/zardus/.bashrc | grep FLAG | cut -d= -f2)
```
> pwn.college{E5lByfm_VGuU81DC9HJ2VG3kiZm.QXyQTM3EDL3UTN0czW}

# Webex questions

## HTML - Source code
> nZ^&@q5&sjJHev0

## HTML - IP Restiriction bypass
Me when curl
```sh
curl "http://challenge01.root-me.org/web-serveur/ch68/" -H 'X-Forwarded-For: 192.168.0.1' 
```
> Ip_$po0Fing

## HTML Open redirect

guess its MD5, use cyberchef to confim

> e6f8a530811d5a479812d7b82fc1a5c5

## HTTP - User-agent
```sh
curl -L 'http://challenge01.root-me.org/web-serveur/ch2' -H 'User-Agent: admin'
```
> rr$Li9%L34qd1AAe27

## HTTP - Directory indexing
look in source code lol
> LINUX

# Spiral cipher
use https://www.dcode.fr/spiral-cipher
taskphase{4r73m1s_n0_fOWL_PL4YPL5y}paddingpadding

# Averages 3 letters to make cipher
GGGIIIFFFIIIGGGDDDGGGAAABBB
GIFIFGDGAB
this has got way too little entropy to figure out, I give up.
