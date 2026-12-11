#include <iostream>
using namespace std;

#define ll long long

// Divide Function returning (q,r)
void divide(ll a, ll b, ll &q, ll &r) {
    ll x = abs(a);
    ll y = abs(b);
    q = x / y;
    r = x % y;
    cout <<a << " = " << b << "*" << q <<  " + " << r << '\n';
}

//implementation of gcd function, we will use struct[lcm also included]
struct GCD {
    ll gcd, step, lcm;
};
GCD euclid_gcd(ll a, ll b) {
    a = abs(a);
    b = abs(b);
    ll prod = a*b;
    // swap (to keep a>=b)
    if (a < b) {
        ll t = a;
        a = b;
        b = t;
    }
    ll ct = 0;
    while(b!=0) {
        ll q,r;
        divide(a, b, q, r);
        ct = ct+1;
        a = b;
        b = r;
    }

    GCD ans;
    ans.gcd = a;
    ans.step = ct;
    if (a == 0) ans.lcm = 0;
    else ans.lcm = prod / a;
    return ans;
}

// Implementing ext_gcd(a,b) returning (g,x,y)
struct ExtGCD {
    ll g, x, y;
};
ExtGCD ext_gcd(ll a, ll b) {
    if (a < 0) {
        ExtGCD ans = ext_gcd(-a, b);
        ans.x = -ans.x;
        return ans;
    }
    if (b < 0) {
        ExtGCD ans = ext_gcd(a, -b);
        ans.y = -ans.y;
        return ans;
    }

}

int main() {
    ll q,r;
    ll a, b;
    cin >> a >> b;
    GCD ans = euclid_gcd(a, b);
    cout << "gcd(" << a << ", " << b << ") = " << ans.gcd << ", steps = " << ans.step << ", lcm = " << ans.lcm << '\n';
    return 0;
}