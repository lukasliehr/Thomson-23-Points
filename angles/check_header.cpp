#include "corrections.hpp"
#include <iostream>
int main() {
    for(auto p:{n23_angles::low,n23_angles::high,n23_angles::deg}) {
        for(int i=3;i<=8;++i) {
            std::cout << p.offset(i) << '\n';
            for(int j=3;j<=8;++j)
                for(int k=3;k<=8;++k)
                    for(int l=3;l<=8;++l){
                        std::int64_t y[7];
                        p.edge(i,j,k,l,y);
                        for(auto a:y)std::cout << a << ' ';
                        std::cout << '\n';
                    }
        }
    }
}
