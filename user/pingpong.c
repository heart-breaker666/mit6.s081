#include "kernel/types.h"
#include "kernel/stat.h"
#include "user/user.h"
int main(int argc,char *argv[]){
    int p1[2];
    int p2[2];
    pipe(p1);
    pipe(p2);
    char buf;
    if(fork() == 0){
        // char* buf;
        write(p1[1],"p",1);
        read(p2[0],&buf,1);
        fprintf(1,"%d: received ping\n",getpid());
        exit(0);
    }
    else{
        // char* buf;
        write(p2[1],"p",1);
        read(p1[0],&buf,1);
        fprintf(1,"%d: received pong\n",getpid());
        exit(0);
        wait(0);
    }
}