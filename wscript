from __future__ import print_function

rtems_version = "7"

try:
    import rtems_waf.rtems as rtems
except:
    print('error: no rtems_waf git submodule')
    import sys
    sys.exit(1)


def init(ctx):
    rtems.init(ctx, version=rtems_version, long_commands=True)


def bsp_configure(conf, arch_bsp):
    # Add BSP specific configuration checks
    pass


def options(opt):
    rtems.options(opt)


def configure(conf):
    rtems.configure(conf, bsp_configure=bsp_configure)


def build(bld):
    rtems.build(bld)
    bld(
        features='c cprogram',
        target='test.exe',
        includes = [
                    "/home/yangn0/RTEMS_devel/src/rtems/testsuites/psxtests/include/",
                    "/home/yangn0/RTEMS_devel/src/rtems/testsuites/support/include/",
                    '/home/yangn0/RTEMS_devel/src/rtems-libbsd/testsuite/include/',
                    '/home/yangn0/RTEMS_devel/src/rtems-libbsd/testsuite/include/rtems/bsd/test/',
                    # '/home/yangn0/RTEMS_devel/src/rtems-lwip/rtemslwip/test'
                    ],
        lib=[
            'tftpfs', 'ftpd', 'telnetd', 'lwip', 'rtemscpu', 'rtemsbsp',
            'rtemstest', 'm', 'z'
        ],
        cflags='-g -O0',
        source=[
            'cjson.c',
            #      'cjson.h',
            #      'flowlabel.h',
            #      'iperf.h',
            'iperf_api.c',
            #      'iperf_api.h',
            'iperf_error.c',
            #      'iperf_auth.h',
            'iperf_auth.c',
            'iperf_client_api.c',
            'iperf_locale.c',
            #      'iperf_locale.h',
            'iperf_server_api.c',
            'iperf_tcp.c',
            #      'iperf_tcp.h',
            'iperf_udp.c',
            #      'iperf_udp.h',
            'iperf_sctp.c',
            #       'iperf_sctp.h',
            'iperf_util.c',
            #       'iperf_util.h',
            'iperf_time.c',
            #       'iperf_time.h',
            'iperf_pthread.c',
            #       'iperf_pthread.h',
            'dscp.c',
            'net.c',
            #      'net.h',
            #      'portable_endian.h',
            #      'queue.h',
            'tcp_info.c',
            'timer.c',
            #      'timer.h',
            'units.c',
            #      'units.h',
            #      'version.h',
            #      'init.c',
            'main.c',
            # 'rtems_iperf.c',
            'lwip_init.c'
        ])
