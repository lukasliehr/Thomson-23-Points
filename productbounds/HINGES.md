# Five simultaneous restrictions from one large nonedge

This geometric consequence of the [orbit floors](../floors/README.md) is independent of the numerical search for their witnesses.

Set $b=0.808$. Suppose the nonedge $xy$ has product $t\ge0.460$. By the [opposite-vertex theorem](../distances/OPPOSITE.md), $t<0.5264$ and the short arc $xy$ crosses a unique edge $zw$ between faces $xzw,yzw$. Write $s=z\cdot w$ and let $a$ be any one of the four side products $x\cdot z,x\cdot w,y\cdot z,y\cdot w$.

Then
$$
 t\le\frac{0.379456-0.232s}{1-s},\qquad
 t\le b-\sqrt{(1-b)(1-a)} .
$$
For instance, $t\ge0.52$ forces all four side products to be at least $0.568$. Combining the first bound with the [mixed crossing inequality](../distances/OPPOSITE.md) gives $0.488\le s<0.50552$. If a single edge has product at most $0.44$, every nonedge for which it is the crossed edge or a side has product strictly below $0.498$.

## Proof

Let $r=(1+t)/2$. Use an orthonormal frame in the directions of $x+y,x-y$ and their normal. Thus $x,y=(\sqrt r,\pm\sqrt{1-r},0)$. Write $p$ for the first coordinate in this frame. At the intersection with the plane of $x,y$, the segment $zw$ has first coordinate at least $\sqrt r$. Indeed the corresponding radial ray meets the chord $xy$ at first coordinate $\sqrt r$, inside the hull, and the crossed edge lies on the hull boundary. Orient the normal and name the endpoints so that $z$ has $p_z\ge\sqrt r$ and positive last coordinate $n_z$, while $w$ has negative last coordinate $-n_w$.

Just as in the [two-blocker argument](../HULL.md), put
$$
 h=\frac{p_z-\sqrt r}{n_z},\qquad
 0\le h\le\frac{b-r}{\sqrt{r-b^2}},\qquad p_w+h n_w\ge\sqrt r .
$$
For completeness the upper bound follows from $p_z\le b/\sqrt r$ and
$$
 1-n_z^2\le p_z^2+\frac{(b-\sqrt r\,p_z)^2}{1-r}\le b^2/r,
$$
where the middle expression increases for $p_z\ge\sqrt r$. The last inequality for $w$ comes from the intersection height. Taking products of $z,w$ with $(1,0,-h)/\sqrt{1+h^2}$ gives
$$
 s\ge\frac{2r}{1+h^2}-1\ge\frac{2(r-b^2)}{1-2b+r}-1.
$$
Since $r\ge0.73$, the denominator is positive. Rearrangement gives the first assertion.

At the high endpoint $z$ both side products are at least $1+t-b$. This exceeds $A=1-(b-t)^2/(1-b)$ because $b-t>1-b$. At $w$, relabel $x,y$ if necessary and let $a=x\cdot w\le v=y\cdot w$. We prove $a\ge A$. Suppose instead $a<A$. Then $a+b<1+t$. Substitution in $p_w+h n_w\ge\sqrt r$ gives
$$
 (1+t-a-v)^2(1-r)(r-b^2)
 \le (b-r)^2\Delta(v),\qquad
 \Delta(v)=1-t^2-a^2-v^2+2tav .
$$
The inequality remains true when $v$ is increased to $b$. To see this, $\Delta$ stays positive by separate concavity and checking the corners of $t\in[0.460,0.5264]$, $a,v\in[0.390625,0.808]$. The lower endpoints hold by the orbit floors. The derivative of $(1+t-a-v)/\sqrt{\Delta(v)}$ with respect to $v$ is
$$
 \frac{(1+t)(1-a)(t-a+v-1)}{\Delta(v)^{3/2}}<0,
$$
since $t+v-1\le0.3344<0.390625\le a$.

At $v=b$ the left side minus the right side factors as
$$
 -\tfrac12(b-a)(1-b)(1+t)
 \big((b-t)^2-(1-b)(1-a)\big).
$$
It is positive under $a<A$, a contradiction. Thus $a\ge A$, equivalent to the claimed second bound since $t<b$.
