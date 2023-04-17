#include <iostream>
using namespace std;

struct abc{
    int arr1[100];
    int arr2[100];
};


int main() {
    struct abc s1;
    int a,b,c,x,y,z,i;
    cin>>a;
    cout<<endl;
    for(i=0;i<a;i++){
     cin>>s1.arr1[i];
     cout<<" ";
     cin>>s1.arr2[i];
     cout<<endl;
    }
    for(x=0;x<a;x++){
        for(y=1;y<2000;y++){
            if(((y*s1.arr1[x])%s1.arr2[x])==0){
                cout<<y<<endl;
                break;
            }
        }
    }
    
	return 0;
}
