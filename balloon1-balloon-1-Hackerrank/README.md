# [Balloon 1](https://www.hackerrank.com/contests/smvec-cse-02-day-07-arrays/challenges/balloon-1/problem?isFullScreen=true)
## Medium
<div class="challenge-body-html"><div class="challenge_problem_statement"><div class="msB challenge_problem_statement_body"><div class="hackdown-content"><svg style="display: none;"><defs id="MathJax_SVG_glyphs"></defs></svg><p>At a fun fair, a street vendor is selling different colours of balloons. He sells N number of different colours of balloons (B[]). The task is to find the colour (odd) of the balloon which is present odd number of times in the bunch of balloons.</p>

<p>Note: If there is more than one colour which is odd in number, then the first colour in the array which is present odd number of times is displayed. The colours of the balloons can all be either upper case or lower case in the array. If all the inputs are even in number, display the message “All are even”.
Explanation:</p>

<pre><code>Example 1:

7  -&gt; Value of N
[r,g,b,b,g,y,y]  -&gt; B[] Elements B[0] to B[N-1], where each input element is sepārated by ṉew line.
</code></pre>

<p>Output :</p>

<pre><code>r -&gt; [r,g,b,b,g,y,y]  -&gt; “r” colour balloon is present odd number of times in the bunch.
</code></pre>

<p>Explanation:</p>

<pre><code>From the input array above:

r: 1 balloon 
g: 2 balloons
b:  2 balloons
y : 2 balloons
</code></pre>

<p>Hence , r is only the balloon which is odd in number.</p>

<pre><code>Example 2:
Input:

10 -&gt; Value of N
[a,b,b,b,c,c,c,a,f,c] -&gt; B[], elements B[0] to B[N-1] where input each element is separated by new line.
</code></pre>

<p>Output :</p>

<pre><code>b-&gt; ‘b’ colour balloon is present odd number of times in the bunch.
</code></pre>

<p>Explanation:</p>

<pre><code>From the input array above:

a: 2 balloons
b: 3 balloons 
c: 4 balloons 
f: 1 balloons 
</code></pre>

<p>Here, both ‘b’ and ‘f’ have odd number of balloons. But ‘b’ colour balloon occurs first.
Hence , b is the output.</p></div></div></div><div class="challenge_input_format"><div class="msB challenge_input_format_title"><p><strong>Input Format</strong></p></div><div class="msB challenge_input_format_body"><div class="hackdown-content"><svg style="display: none;"><defs id="MathJax_SVG_glyphs"></defs></svg><p>Input Format for testing
The candidate has to write the code to accept: 2 input </p>

<p>First input: Accept value for number of N(Positive integer number).
Second Input : Accept N number of character values (B[]), where each value is separated by a new line.</p></div></div></div><div class="challenge_constraints"><div class="msB challenge_constraints_title"><p><strong>Constraints</strong></p></div><div class="msB challenge_constraints_body"><div class="hackdown-content"><svg style="display: none;"><defs id="MathJax_SVG_glyphs"></defs></svg><p>3&lt;=N&lt;=50
B[i]={{a-z} or {A-Z}}</p></div></div></div><div class="challenge_output_format"><div class="msB challenge_output_format_title"><p><strong>Output Format</strong></p></div><div class="msB challenge_output_format_body"><div class="hackdown-content"><svg style="display: none;"><defs id="MathJax_SVG_glyphs"></defs></svg><p>Output format for testing
The output should be a single literal (Check the output in example 1 and example 2)</p></div></div></div><div class="challenge_sample_input"><div class="msB challenge_sample_input_title"><p><strong>Sample Input 0</strong></p></div><div class="msB challenge_sample_input_body"><div class="hackdown-content"><svg style="display: none;"><defs id="MathJax_SVG_glyphs"></defs></svg><div class="highlight"><pre><span></span><span class="err">6</span>
<span class="err">y h y f h h</span>
</pre></div>
</div></div></div><div class="challenge_sample_output"><div class="msB challenge_sample_output_title"><p><strong>Sample Output 0</strong></p></div><div class="msB challenge_sample_output_body"><div class="hackdown-content"><svg style="display: none;"><defs id="MathJax_SVG_glyphs"></defs></svg><div class="highlight"><pre><span></span><span class="err">h</span>
</pre></div>
</div></div></div></div>