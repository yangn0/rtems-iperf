#!/bin/bash
export rtems_version=7
export arch=aarch64
# export bsp=raspberrypi4b
# export bsp=a53_lp64_qemu
# export bsp=a72_lp64_qemu
# export bsp=xilinx_versal_qemu
export bsp=zynqmp_qemu

# export arch=arm
# export bsp=xilinx_zynq_a9_qemu

export PATH=$HOME/RTEMS_devel/rtems/$rtems_version/bin:$PATH

cd $HOME/RTEMS_devel/src/rtems-iperf/
./waf distclean
./waf configure --prefix=$HOME/RTEMS_devel/rtems/$rtems_version --rtems-bsp=$arch/$bsp
./waf
./waf install

app=$HOME/RTEMS_devel/src/rtems-iperf/build/aarch64-rtems7-zynqmp_qemu/test.exe
# app=/home/yangn0/RTEMS_devel/src/rtems-strongswan/build/arm-rtems6-xilinx_zynq_a9_qemu/rtems_charon.exe

if [ "$bsp" = xilinx_zynq_a9_qemu ]; then

  # sudo ip tuntap add qtap mode tap user $(whoami)
  # sudo ip link set dev qtap up
  # sudo ip addr add 192.168.1.1/24 dev qtap

  qemu-system-arm -serial null -serial mon:stdio -nographic \
    -M xilinx-zynq-a9 -m 256M \
    -net nic,model=cadence_gem \
    -net tap,ifname=qtap,script=no,downscript=no \
    -kernel $app
fi

if [ "$bsp" = zynqmp_qemu ]; then
  if [ "$(uname)" == "Darwin" ]; then
    qemu-system-aarch64 -no-reboot -nographic \
      -serial mon:stdio -machine xlnx-zcu102 -m 4096 \
      -kernel $app

  elif [ "$(expr substr $(uname -s) 1 5)" == "Linux" ]; then
    # sudo ip tuntap add qtap mode tap user $(whoami)
    # sudo ip link set dev qtap up
    # sudo ip addr add 192.168.100.1/24 dev qtap
    qemu-system-aarch64  -no-reboot -nographic \
      -serial mon:stdio -machine xlnx-zcu102 -m 4096 \
      -net nic,model=cadence_gem \
      -net tap,ifname=qtap,script=no,downscript=no \
      -kernel $app
  fi
fi
