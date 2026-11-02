#include "kernel/types.h"
#include "kernel/stat.h"
#include "user/user.h"
int main(int argc,char *argv[]){
    if(argc != 2){
        fprintf(2,"sleep: wrong number of arguments\n");
        exit(1);
    }
    int n = atoi(argv[1]);
    if(n < 0){
        fprintf(2,"sleep: argument must be non-negative\n");
        exit(1);
    }
    sleep(n);
    exit(0);
}