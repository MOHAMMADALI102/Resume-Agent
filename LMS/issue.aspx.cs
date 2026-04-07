using System;
using System.Collections.Generic;
using System.Linq;
using System.Web;
using System.Web.UI;
using System.Web.UI.WebControls;
using System.Data.SqlClient;
using System.Data;

namespace LMS
{
    public partial class issue : System.Web.UI.Page
    {
        SqlConnection con = new SqlConnection(@"Data Source=.\SQLEXPRESS;AttachDbFilename=|DataDirectory|\book_master.mdf;Integrated Security=True;User Instance=True");
        protected void Page_Load(object sender, EventArgs e)
        {
            datacollection();
        }

        protected void Button1_Click(object sender, EventArgs e)
        {
            Response.Redirect("Main.aspx");
        }
        public void datacollection()
        { 
            SqlCommand cmd =new SqlCommand("select * from Book_Master",con);
            SqlDataAdapter sda =new SqlDataAdapter(cmd);
            DataSet ds = new DataSet();
            sda.Fill(ds);
            IssueBook.DataTextField = "book_title";
            IssueBook.DataValueField = "book_id";
            IssueBook.DataSource = ds;
            IssueBook.DataBind();
            
        }
      
        protected void Button2_Click(object sender, EventArgs e)
        {
            SqlCommand cmd = new SqlCommand("insert into Borrow_table values('" + IssueBook.Text + "','3','" + issuedate.Text + "','" + renewbook.Text + "','" + returnbook.Text + "','" + addtotal .Text+ "')", con);
            con.Open();
            cmd.ExecuteNonQuery();
            con.Close();
        }
    }
}